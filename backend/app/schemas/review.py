from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ReviewCreate(BaseModel):
    client_name: str = Field(..., min_length=1, max_length=100)
    company: Optional[str] = Field(None, max_length=100)
    content: str = Field(..., min_length=1)
    rating: int = Field(..., ge=1, le=5)


class ReviewUpdate(BaseModel):
    client_name: Optional[str] = Field(None, min_length=1, max_length=100)
    company: Optional[str] = Field(None, max_length=100)
    content: Optional[str] = Field(None, min_length=1)
    rating: Optional[int] = Field(None, ge=1, le=5)


class ReviewResponse(BaseModel):
    id: str
    client_name: str
    company: Optional[str]
    content: str
    rating: int
    created_at: datetime

    class Config:
        from_attributes = True
