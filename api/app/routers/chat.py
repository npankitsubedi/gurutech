from fastapi import APIRouter
from app.schemas.chat import ChatProxyRequest, ChatResponse
from app.services.chatbot_client import chatbot_client

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(data: ChatProxyRequest):
    """Proxy chat message to the Chatbot service, passing message and history."""
    result = await chatbot_client.send_message(
        message=data.message,
        session_id=data.session_id,
        history=[msg.model_dump() for msg in data.history],
    )
    return result
