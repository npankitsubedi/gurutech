from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(..., min_length=1, max_length=2000)


class HandoffPayload(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    phone: str = Field(..., pattern=r"^\+?[\d\s\-\(\)]+$")
    email: EmailStr
    original_question: str
    session_id: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: str = Field(..., min_length=1)
    history: list[ChatMessage] = Field(default_factory=list, max_length=20)


class ChatResponse(BaseModel):
    response: str
    handoff_active: bool = False
    error: bool = False
    handoff_payload: HandoffPayload | None = None


class ReindexResponse(BaseModel):
    status: str
    documents_indexed: int
    chunks_created: int
