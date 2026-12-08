import httpx
from fastapi import HTTPException
from app.config import settings


# Default timeout: 10s connect, 30s read
DEFAULT_TIMEOUT = httpx.Timeout(connect=10.0, read=30.0, write=30.0, pool=10.0)


class BackendClient:
    """Async HTTP client for proxying requests to the Backend service."""

    def __init__(self):
        self.base_url = settings.backend_url

    async def _request(
        self, method: str, path: str, **kwargs
    ) -> httpx.Response:
        """
        Make a request to the backend service with proper error mapping:
        - Connection refused / timeout → HTTPException 503
        - Target 4xx → forward status code and error body as-is
        - Target 5xx → HTTPException 502 with sanitized message
        """
        try:
            async with httpx.AsyncClient(timeout=DEFAULT_TIMEOUT) as client:
                response = await client.request(
                    method, f"{self.base_url.rstrip('/')}{path}", **kwargs
                )
        except (httpx.ConnectError, httpx.ConnectTimeout):
            raise HTTPException(
                status_code=503,
                detail="Backend service unavailable",
            )
        except httpx.TimeoutException:
            raise HTTPException(
                status_code=503,
                detail="Backend service request timed out",
            )

        # Target returns 5xx → 502 Bad Gateway with sanitized message
        if response.status_code >= 500:
            raise HTTPException(
                status_code=502,
                detail="Internal service error",
            )

        # Target returns 4xx → forward the status code and error body as-is
        if response.status_code >= 400:
            try:
                error_body = response.json()
            except Exception:
                error_body = {"detail": response.text}
            raise HTTPException(
                status_code=response.status_code,
                detail=error_body.get("detail", "Backend error"),
            )

        return response

    async def get(self, path: str, params: dict | None = None) -> httpx.Response:
        """Send a GET request to the backend."""
        return await self._request("GET", path, params=params)

    async def post(
        self, path: str, json: dict | None = None, **kwargs
    ) -> httpx.Response:
        """Send a POST request to the backend."""
        return await self._request("POST", path, json=json, **kwargs)

    async def put(self, path: str, json: dict | None = None) -> httpx.Response:
        """Send a PUT request to the backend."""
        return await self._request("PUT", path, json=json)

    async def delete(self, path: str) -> httpx.Response:
        """Send a DELETE request to the backend."""
        return await self._request("DELETE", path)

    # --- Blogs ---

    async def get_blogs(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self.get("/blogs/", params={"skip": skip, "limit": limit})
        return response.json()

    async def get_blog(self, blog_id: str) -> dict:
        response = await self.get(f"/blogs/{blog_id}")
        return response.json()

    async def get_blog_by_slug(self, slug: str) -> dict:
        response = await self.get(f"/blogs/slug/{slug}")
        return response.json()

    async def create_blog(self, data: dict) -> dict:
        response = await self.post("/blogs/", json=data)
        return response.json()

    async def update_blog(self, blog_id: str, data: dict) -> dict:
        response = await self.put(f"/blogs/{blog_id}", json=data)
        return response.json()

    async def delete_blog(self, blog_id: str) -> None:
        await self.delete(f"/blogs/{blog_id}")

    # --- Reviews ---

    async def get_reviews(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self.get("/reviews/", params={"skip": skip, "limit": limit})
        return response.json()

    async def get_review(self, review_id: str) -> dict:
        response = await self.get(f"/reviews/{review_id}")
        return response.json()

    async def create_review(self, data: dict) -> dict:
        response = await self.post("/reviews/", json=data)
        return response.json()

    async def update_review(self, review_id: str, data: dict) -> dict:
        response = await self.put(f"/reviews/{review_id}", json=data)
        return response.json()

    async def delete_review(self, review_id: str) -> None:
        await self.delete(f"/reviews/{review_id}")

    # --- Projects ---

    async def get_projects(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self.get("/projects/", params={"skip": skip, "limit": limit})
        return response.json()

    async def get_project(self, project_id: str) -> dict:
        response = await self.get(f"/projects/{project_id}")
        return response.json()

    async def get_project_by_slug(self, slug: str) -> dict:
        response = await self.get(f"/projects/slug/{slug}")
        return response.json()

    async def create_project(self, data: dict) -> dict:
        response = await self.post("/projects/", json=data)
        return response.json()

    async def update_project(self, project_id: str, data: dict) -> dict:
        response = await self.put(f"/projects/{project_id}", json=data)
        return response.json()

    async def delete_project(self, project_id: str) -> None:
        await self.delete(f"/projects/{project_id}")

    # --- Images ---

    async def get_images(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self.get("/images/", params={"skip": skip, "limit": limit})
        return response.json()

    async def get_image(self, image_id: str) -> dict:
        response = await self.get(f"/images/{image_id}")
        return response.json()

    async def upload_image(
        self, file_content: bytes, filename: str, content_type: str
    ) -> dict:
        files = {"file": (filename, file_content, content_type)}
        response = await self._request("POST", "/images/", files=files)
        return response.json()

    async def delete_image(self, image_id: str) -> None:
        await self.delete(f"/images/{image_id}")


backend_client = BackendClient()
