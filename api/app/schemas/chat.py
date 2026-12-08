from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.contact import HandoffPayload


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(..., min_length=1, max_length=2000)


class ChatProxyRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: str = Field(..., min_length=1)
    history: list[ChatMessage] = Field(default_factory=list, max_length=20)


class ChatResponse(BaseModel):
    response: str
    handoff_active: bool = False
    error: bool = False


class ChatbotResponse(ChatResponse):
    handoff_payload: HandoffPayload | None = None
