import re

from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import Optional


_SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class BlogCreate(BaseModel):
    """Request schema for creating a blog post."""

    title: str = Field(..., min_length=1, max_length=200)
    slug: str = Field(..., min_length=1, max_length=200)
    content: str = Field(..., min_length=1)
    author: str = Field(..., min_length=1, max_length=100)

    @field_validator("slug")
    @classmethod
    def validate_slug(cls, v: str) -> str:
        """Ensure slug is URL-friendly (lowercase alphanumeric with hyphens)."""
        if not _SLUG_PATTERN.match(v):
            raise ValueError(
                "Slug must be URL-friendly: lowercase letters, numbers, "
                "and hyphens only (no leading/trailing hyphens or consecutive hyphens)"
            )
        return v


class BlogUpdate(BaseModel):
    """Request schema for updating a blog post. All fields are optional."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    slug: Optional[str] = Field(None, min_length=1, max_length=200)
    content: Optional[str] = Field(None, min_length=1)
    author: Optional[str] = Field(None, min_length=1, max_length=100)

    @field_validator("slug")
    @classmethod
    def validate_slug(cls, v: Optional[str]) -> Optional[str]:
        """Ensure slug is URL-friendly if provided."""
        if v is not None and not _SLUG_PATTERN.match(v):
            raise ValueError(
                "Slug must be URL-friendly: lowercase letters, numbers, "
                "and hyphens only (no leading/trailing hyphens or consecutive hyphens)"
            )
        return v


class BlogResponse(BaseModel):
    """Response schema for blog post data."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    slug: str
    content: str
    author: str
    published_at: datetime
    updated_at: datetime
