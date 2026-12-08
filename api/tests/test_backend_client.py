"""Unit tests for the Backend proxy client."""

import pytest
import httpx
from unittest.mock import AsyncMock, patch
from fastapi import HTTPException

from app.services.backend_client import BackendClient


@pytest.fixture
def client():
    return BackendClient()


# --- Connection error mapping ---


@pytest.mark.asyncio
async def test_connection_error_raises_503(client):
    """Connection refused raises HTTPException with 503 status."""
    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        side_effect=httpx.ConnectError("Connection refused"),
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get("/blogs/")

    assert exc_info.value.status_code == 503
    assert "unavailable" in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_connect_timeout_raises_503(client):
    """Connection timeout raises HTTPException with 503 status."""
    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        side_effect=httpx.ConnectTimeout("Connection timed out"),
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get("/blogs/")

    assert exc_info.value.status_code == 503
    assert "unavailable" in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_read_timeout_raises_503(client):
    """Read timeout raises HTTPException with 503 status."""
    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        side_effect=httpx.ReadTimeout("Read timed out"),
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get("/blogs/")

    assert exc_info.value.status_code == 503
    assert "timed out" in exc_info.value.detail.lower()


# --- 4xx forwarding ---


@pytest.mark.asyncio
async def test_404_forwarded_as_is(client):
    """404 from Backend is forwarded with same status code and detail."""
    mock_response = httpx.Response(
        404,
        json={"detail": "Blog not found"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get_blog("nonexistent-id")

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Blog not found"


@pytest.mark.asyncio
async def test_422_forwarded_as_is(client):
    """422 Validation error from Backend is forwarded."""
    mock_response = httpx.Response(
        422,
        json={"detail": "title: field required"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.create_blog({})

    assert exc_info.value.status_code == 422
    assert exc_info.value.detail == "title: field required"


@pytest.mark.asyncio
async def test_400_forwarded_as_is(client):
    """400 Bad Request from Backend is forwarded."""
    mock_response = httpx.Response(
        400,
        json={"detail": "Unsupported image format"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.upload_image(b"data", "test.bmp", "image/bmp")

    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Unsupported image format"


@pytest.mark.asyncio
async def test_4xx_without_detail_field(client):
    """4xx response without 'detail' field uses fallback message."""
    mock_response = httpx.Response(
        429,
        json={"error": "Rate limited"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get("/blogs/")

    assert exc_info.value.status_code == 429
    assert exc_info.value.detail == "Backend error"


@pytest.mark.asyncio
async def test_4xx_non_json_response(client):
    """4xx response with non-JSON body uses text as detail."""
    mock_response = httpx.Response(
        400,
        text="Bad Request",
        headers={"content-type": "text/plain"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get("/blogs/")

    assert exc_info.value.status_code == 400


# --- 5xx mapping to 502 ---


@pytest.mark.asyncio
async def test_500_mapped_to_502(client):
    """500 Internal Server Error from Backend maps to 502."""
    mock_response = httpx.Response(
        500,
        json={"detail": "Internal traceback info that should not be exposed"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get_blogs()

    assert exc_info.value.status_code == 502
    assert "internal service error" in exc_info.value.detail.lower()
    # Original detail should NOT be exposed
    assert "traceback" not in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_503_from_backend_mapped_to_502(client):
    """503 from Backend is a 5xx, so it maps to 502."""
    mock_response = httpx.Response(
        503,
        json={"detail": "Service overloaded"},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        with pytest.raises(HTTPException) as exc_info:
            await client.get_blogs()

    assert exc_info.value.status_code == 502
    assert "internal service error" in exc_info.value.detail.lower()


# --- Successful requests ---


@pytest.mark.asyncio
async def test_get_blogs_success(client):
    """Successful GET /blogs/ returns blog list."""
    blogs = [{"id": "1", "title": "Test Blog", "slug": "test-blog"}]
    mock_response = httpx.Response(200, json=blogs)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        result = await client.get_blogs()

    assert result == blogs


@pytest.mark.asyncio
async def test_get_blogs_with_pagination(client):
    """GET /blogs/ passes skip and limit query params."""
    mock_response = httpx.Response(200, json=[])

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.get_blogs(skip=10, limit=5)

    call_args = mock_req.call_args
    assert call_args[1]["params"] == {"skip": 10, "limit": 5}


@pytest.mark.asyncio
async def test_create_blog_success(client):
    """Successful POST /blogs/ returns created blog."""
    blog_data = {"title": "New Blog", "content": "Content here"}
    created = {**blog_data, "id": "uuid-123", "slug": "new-blog"}
    mock_response = httpx.Response(200, json=created)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        result = await client.create_blog(blog_data)

    assert result == created


@pytest.mark.asyncio
async def test_update_blog_success(client):
    """Successful PUT /blogs/{id} returns updated blog."""
    updated = {"id": "uuid-123", "title": "Updated Title"}
    mock_response = httpx.Response(200, json=updated)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        result = await client.update_blog("uuid-123", {"title": "Updated Title"})

    assert result == updated


@pytest.mark.asyncio
async def test_delete_blog_success(client):
    """Successful DELETE /blogs/{id} completes without error."""
    mock_response = httpx.Response(200, json=None)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        await client.delete_blog("uuid-123")  # Should not raise


@pytest.mark.asyncio
async def test_upload_image_success(client):
    """Successful image upload returns image metadata."""
    image_meta = {"id": "img-1", "filename": "photo.jpg", "content_type": "image/jpeg"}
    mock_response = httpx.Response(200, json=image_meta)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ):
        result = await client.upload_image(b"\xff\xd8\xff", "photo.jpg", "image/jpeg")

    assert result == image_meta


@pytest.mark.asyncio
async def test_base_url_from_config(client):
    """Client uses backend_url from config."""
    assert client.base_url == "http://localhost:8001"


@pytest.mark.asyncio
async def test_binding_url_trailing_slash_does_not_duplicate_path(client):
    client.base_url += "/"
    mock_response = httpx.Response(200, json=[])

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.get("/reviews/")

    assert mock_req.call_args[0][1] == "http://localhost:8001/reviews/"


# --- HTTP method helpers ---


@pytest.mark.asyncio
async def test_get_method_sends_get_request(client):
    """The get() helper sends a GET request."""
    mock_response = httpx.Response(200, json=[])

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.get("/reviews/", params={"skip": 0, "limit": 10})

    call_args = mock_req.call_args
    assert call_args[0][0] == "GET"
    assert "http://localhost:8001/reviews/" in call_args[0][1]


@pytest.mark.asyncio
async def test_post_method_sends_json(client):
    """The post() helper sends a POST request with JSON body."""
    mock_response = httpx.Response(200, json={"id": "1"})

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.post("/reviews/", json={"content": "Great service"})

    call_args = mock_req.call_args
    assert call_args[0][0] == "POST"
    assert call_args[1]["json"] == {"content": "Great service"}


@pytest.mark.asyncio
async def test_put_method_sends_json(client):
    """The put() helper sends a PUT request with JSON body."""
    mock_response = httpx.Response(200, json={"id": "1"})

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.put("/reviews/1", json={"content": "Updated"})

    call_args = mock_req.call_args
    assert call_args[0][0] == "PUT"
    assert call_args[1]["json"] == {"content": "Updated"}


@pytest.mark.asyncio
async def test_delete_method_sends_delete_request(client):
    """The delete() helper sends a DELETE request."""
    mock_response = httpx.Response(200, json=None)

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.delete("/reviews/1")

    call_args = mock_req.call_args
    assert call_args[0][0] == "DELETE"
