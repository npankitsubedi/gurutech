import httpx
from app.config import settings
from app.middleware.error_handler import APIError


class BackendClient:
    def __init__(self):
        self.base_url = settings.backend_url

    async def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        """Make a request to the backend, handling connection errors."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.request(
                    method, f"{self.base_url}{path}", **kwargs
                )
                if response.status_code == 404:
                    raise APIError(404, "Resource not found")
                if response.status_code >= 400:
                    detail = response.json().get("detail", "Backend error")
                    raise APIError(response.status_code, detail)
                return response
        except httpx.ConnectError:
            raise APIError(503, "Backend service unavailable")

    # Blogs
    async def get_blogs(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self._request("GET", f"/blogs/?skip={skip}&limit={limit}")
        return response.json()

    async def get_blog(self, blog_id: str) -> dict:
        response = await self._request("GET", f"/blogs/{blog_id}")
        return response.json()

    async def create_blog(self, data: dict) -> dict:
        response = await self._request("POST", "/blogs/", json=data)
        return response.json()

    async def update_blog(self, blog_id: str, data: dict) -> dict:
        response = await self._request("PUT", f"/blogs/{blog_id}", json=data)
        return response.json()

    async def delete_blog(self, blog_id: str) -> None:
        await self._request("DELETE", f"/blogs/{blog_id}")

    # Reviews
    async def get_reviews(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self._request("GET", f"/reviews/?skip={skip}&limit={limit}")
        return response.json()

    async def get_review(self, review_id: str) -> dict:
        response = await self._request("GET", f"/reviews/{review_id}")
        return response.json()

    async def create_review(self, data: dict) -> dict:
        response = await self._request("POST", "/reviews/", json=data)
        return response.json()

    async def update_review(self, review_id: str, data: dict) -> dict:
        response = await self._request("PUT", f"/reviews/{review_id}", json=data)
        return response.json()

    async def delete_review(self, review_id: str) -> None:
        await self._request("DELETE", f"/reviews/{review_id}")

    # Projects
    async def get_projects(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self._request("GET", f"/projects/?skip={skip}&limit={limit}")
        return response.json()

    async def get_project(self, project_id: str) -> dict:
        response = await self._request("GET", f"/projects/{project_id}")
        return response.json()

    async def create_project(self, data: dict) -> dict:
        response = await self._request("POST", "/projects/", json=data)
        return response.json()

    async def update_project(self, project_id: str, data: dict) -> dict:
        response = await self._request("PUT", f"/projects/{project_id}", json=data)
        return response.json()

    async def delete_project(self, project_id: str) -> None:
        await self._request("DELETE", f"/projects/{project_id}")

    # Images
    async def get_images(self, skip: int = 0, limit: int = 100) -> list[dict]:
        response = await self._request("GET", f"/images/?skip={skip}&limit={limit}")
        return response.json()

    async def get_image(self, image_id: str) -> dict:
        response = await self._request("GET", f"/images/{image_id}")
        return response.json()

    async def upload_image(self, file_content: bytes, filename: str, content_type: str) -> dict:
        files = {"file": (filename, file_content, content_type)}
        response = await self._request("POST", "/images/", files=files)
        return response.json()

    async def delete_image(self, image_id: str) -> None:
        await self._request("DELETE", f"/images/{image_id}")


backend_client = BackendClient()
