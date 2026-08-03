from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Optional


class ReviewCreate(BaseModel):
    """Request schema for creating a review."""

    reviewer_name: str = Field(..., min_length=1, max_length=100)
    company: Optional[str] = Field(None, max_length=200)
    content: str = Field(..., min_length=1)
    rating: int = Field(..., ge=1, le=5, description="Rating from 1 to 5")


class ReviewUpdate(BaseModel):
    """Request schema for updating a review. All fields are optional."""

    reviewer_name: Optional[str] = Field(None, min_length=1, max_length=100)
    company: Optional[str] = Field(None, max_length=200)
    content: Optional[str] = Field(None, min_length=1)
    rating: Optional[int] = Field(None, ge=1, le=5, description="Rating from 1 to 5")


class ReviewResponse(BaseModel):
    """Response schema for review data."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    reviewer_name: str
    company: Optional[str] = None
    content: str
    rating: int = Field(..., ge=1, le=5)
    created_at: datetime
