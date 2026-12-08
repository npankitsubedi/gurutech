import logging

from fastapi import APIRouter
from app.middleware.error_handler import APIError
from app.schemas.chat import ChatbotResponse, ChatProxyRequest, ChatResponse
from app.services.chatbot_client import chatbot_client
from app.services.email import send_handoff_email

router = APIRouter()
logger = logging.getLogger(__name__)

HANDOFF_SUCCESS_MESSAGE = (
    "Your information has been forwarded to the customer service team. "
    "They will reach out to you soon!"
)
HANDOFF_FAILURE_MESSAGE = (
    "I'm sorry, but I was unable to forward your information at this time. "
    "Please try contacting Guru Technology directly via the website contact form."
)

@router.post("/", response_model=ChatResponse)
async def chat(data: ChatProxyRequest):
    """Proxy chat message to the Chatbot service, passing message and history."""
    result = await chatbot_client.send_message(
        message=data.message,
        session_id=data.session_id,
        history=[msg.model_dump() for msg in data.history],
    )
    chatbot_response = ChatbotResponse.model_validate(result)
    if chatbot_response.handoff_payload is None:
        return ChatResponse(
            response=chatbot_response.response,
            handoff_active=chatbot_response.handoff_active,
            error=chatbot_response.error,
        )

    handoff = chatbot_response.handoff_payload
    try:
        send_handoff_email(
            name=handoff.name,
            phone=handoff.phone,
            email=str(handoff.email),
            original_question=handoff.original_question,
        )
    except APIError as exc:
        logger.error(
            "Failed to send chat handoff email for session %s: %s",
            handoff.session_id,
            exc.detail,
        )
        return ChatResponse(
            response=HANDOFF_FAILURE_MESSAGE,
            handoff_active=False,
            error=True,
        )

    return ChatResponse(
        response=HANDOFF_SUCCESS_MESSAGE,
        handoff_active=False,
        error=False,
    )
