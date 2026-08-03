import httpx
from fastapi import APIRouter
from app.config import settings
from app.schemas.chat import ChatRequest, ChatResponse
from app.middleware.error_handler import APIError

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(data: ChatRequest):
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{settings.chatbot_url}/chat",
                json=data.model_dump(),
                timeout=30.0,
            )
            if response.status_code != 200:
                raise APIError(502, "Chatbot service error")
            return response.json()
    except httpx.ConnectError:
        raise APIError(503, "Chatbot service unavailable")
    except httpx.TimeoutException:
        raise APIError(504, "Chatbot service timeout")
