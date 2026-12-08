"""Unit tests for the Chatbot proxy client."""

import pytest
import httpx
from unittest.mock import AsyncMock, patch, MagicMock

from app.services.chatbot_client import ChatbotClient
from app.middleware.error_handler import APIError


@pytest.fixture
def client():
    return ChatbotClient()


@pytest.mark.asyncio
async def test_send_message_success(client):
    """Successful chat message returns response from Chatbot service."""
    mock_response = httpx.Response(
        200,
        json={"response": "Hello! How can I help?", "handoff_active": False, "error": False},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        result = await client.send_message("Hi", "session-123", [])

    assert result == {"response": "Hello! How can I help?", "handoff_active": False, "error": False}


@pytest.mark.asyncio
async def test_binding_url_trailing_slash_does_not_duplicate_path(client):
    client.base_url += "/"
    mock_response = httpx.Response(
        200,
        json={"response": "Hello!", "handoff_active": False, "error": False},
    )

    with patch(
        "httpx.AsyncClient.request",
        new_callable=AsyncMock,
        return_value=mock_response,
    ) as mock_req:
        await client.send_message("Hi", "session-123")

    assert mock_req.call_args[0][1] == "http://localhost:8002/chat"


@pytest.mark.asyncio
async def test_send_message_with_history(client):
    """Chat message with conversation history forwards all fields."""
    history = [
        {"role": "user", "content": "What services do you offer?"},
        {"role": "assistant", "content": "We offer AI, IoT, and more."},
    ]
    mock_response = httpx.Response(
        200,
        json={"response": "We specialize in AI strategy.", "handoff_active": False, "error": False},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response) as mock_req:
        result = await client.send_message("Tell me more about AI", "session-456", history)

    # Verify correct payload was sent
    call_args = mock_req.call_args
    assert call_args[1]["json"]["message"] == "Tell me more about AI"
    assert call_args[1]["json"]["session_id"] == "session-456"
    assert call_args[1]["json"]["history"] == history
    assert result["response"] == "We specialize in AI strategy."


@pytest.mark.asyncio
async def test_send_message_default_empty_history(client):
    """When history is None, defaults to empty list."""
    mock_response = httpx.Response(
        200,
        json={"response": "Hello!", "handoff_active": False, "error": False},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response) as mock_req:
        await client.send_message("Hi", "session-789")

    call_args = mock_req.call_args
    assert call_args[1]["json"]["history"] == []


@pytest.mark.asyncio
async def test_connection_error_raises_503(client):
    """Connection refused raises APIError with 503 status."""
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, side_effect=httpx.ConnectError("Connection refused")):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "session-1")

    assert exc_info.value.status_code == 503
    assert "unavailable" in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_timeout_raises_503(client):
    """Timeout raises APIError with 503 status."""
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, side_effect=httpx.TimeoutException("Request timed out")):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "session-1")

    assert exc_info.value.status_code == 503
    assert "timeout" in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_4xx_forwarded_as_is(client):
    """4xx errors from Chatbot are forwarded with same status code."""
    mock_response = httpx.Response(
        422,
        json={"detail": "Invalid message format"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("", "session-1")

    assert exc_info.value.status_code == 422
    assert exc_info.value.detail == "Invalid message format"


@pytest.mark.asyncio
async def test_400_forwarded_as_is(client):
    """400 Bad Request from Chatbot is forwarded."""
    mock_response = httpx.Response(
        400,
        json={"detail": "Message too long"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("x" * 5000, "session-1")

    assert exc_info.value.status_code == 400
    assert exc_info.value.detail == "Message too long"


@pytest.mark.asyncio
async def test_404_forwarded_as_is(client):
    """404 from Chatbot is forwarded."""
    mock_response = httpx.Response(
        404,
        json={"detail": "Session not found"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "nonexistent-session")

    assert exc_info.value.status_code == 404
    assert exc_info.value.detail == "Session not found"


@pytest.mark.asyncio
async def test_5xx_mapped_to_502(client):
    """5xx errors from Chatbot are mapped to 502 with sanitized message."""
    mock_response = httpx.Response(
        500,
        json={"detail": "Internal traceback info that should not be exposed"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "session-1")

    assert exc_info.value.status_code == 502
    assert "internal error" in exc_info.value.detail.lower()
    # Original error detail should NOT be exposed
    assert "traceback" not in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_503_from_chatbot_mapped_to_502(client):
    """503 from Chatbot is a 5xx, so it maps to 502."""
    mock_response = httpx.Response(
        503,
        json={"detail": "Service overloaded"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "session-1")

    assert exc_info.value.status_code == 502
    assert "internal error" in exc_info.value.detail.lower()


@pytest.mark.asyncio
async def test_health_check_success(client):
    """Health check returns response on success."""
    mock_response = httpx.Response(
        200,
        json={"status": "healthy"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        result = await client.health_check()

    assert result == {"status": "healthy"}


@pytest.mark.asyncio
async def test_health_check_connection_error(client):
    """Health check raises 503 when Chatbot is unreachable."""
    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, side_effect=httpx.ConnectError("Connection refused")):
        with pytest.raises(APIError) as exc_info:
            await client.health_check()

    assert exc_info.value.status_code == 503


@pytest.mark.asyncio
async def test_base_url_from_config(client):
    """Client uses chatbot_url from config."""
    assert client.base_url == "http://localhost:8002"


@pytest.mark.asyncio
async def test_4xx_without_detail_field(client):
    """4xx response without 'detail' field uses fallback message."""
    mock_response = httpx.Response(
        429,
        json={"error": "Rate limited"},
    )

    with patch("httpx.AsyncClient.request", new_callable=AsyncMock, return_value=mock_response):
        with pytest.raises(APIError) as exc_info:
            await client.send_message("Hi", "session-1")

    assert exc_info.value.status_code == 429
    assert exc_info.value.detail == "Client error"
