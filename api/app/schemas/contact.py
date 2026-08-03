from pydantic import BaseModel, EmailStr, Field


class ContactRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    subject: str = Field(..., min_length=1, max_length=200)
    message: str = Field(..., min_length=1, max_length=5000)


class HandoffPayload(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    phone: str = Field(..., pattern=r"^\+?[\d\s\-\(\)]+$")
    email: EmailStr
    original_question: str = Field(..., min_length=1)
    session_id: str = Field(..., min_length=1)


class ContactResponse(BaseModel):
    success: bool
    message: str
