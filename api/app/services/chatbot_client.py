import httpx
from app.config import settings
from app.middleware.error_handler import APIError


class ChatbotClient:
    def __init__(self):
        self.base_url = settings.chatbot_url

    async def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        """Make a request to the Chatbot service, handling connection and HTTP errors."""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.request(
                    method, f"{self.base_url.rstrip('/')}{path}", **kwargs
                )
                if 400 <= response.status_code < 500:
                    # Forward 4xx errors as-is
                    detail = response.json().get("detail", "Client error")
                    raise APIError(response.status_code, detail)
                if response.status_code >= 500:
                    # Map 5xx to 502 Bad Gateway with sanitized message
                    raise APIError(502, "Chatbot service encountered an internal error")
                return response
        except httpx.ConnectError:
            raise APIError(503, "Chatbot service unavailable")
        except httpx.TimeoutException:
            raise APIError(503, "Chatbot service unavailable (timeout)")
        except APIError:
            raise

    async def send_message(self, message: str, session_id: str, history: list[dict] | None = None) -> dict:
        """Proxy a chat message to the Chatbot service."""
        payload = {
            "message": message,
            "session_id": session_id,
            "history": history or [],
        }
        response = await self._request("POST", "/chat", json=payload)
        return response.json()

    async def health_check(self) -> dict:
        """Check the health of the Chatbot service."""
        response = await self._request("GET", "/health")
        return response.json()


chatbot_client = ChatbotClient()
