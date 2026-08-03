import json
import re

from pydantic import BaseModel, ConfigDict, Field, field_validator
from datetime import datetime
from typing import Any, List, Optional


_SLUG_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


class ProjectCreate(BaseModel):
    """Request schema for creating a project."""

    title: str = Field(..., min_length=1, max_length=200)
    slug: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)
    client: Optional[str] = Field(None, max_length=100)
    sector: Optional[str] = Field(None, max_length=100)
    technologies: List[str] = Field(default_factory=list)
    images: List[str] = Field(default_factory=list)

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


class ProjectUpdate(BaseModel):
    """Request schema for updating a project. All fields are optional."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    slug: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, min_length=1)
    client: Optional[str] = Field(None, max_length=100)
    sector: Optional[str] = Field(None, max_length=100)
    technologies: Optional[List[str]] = None
    images: Optional[List[str]] = None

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


class ProjectResponse(BaseModel):
    """Response schema for project data."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    slug: str
    description: str
    client: Optional[str] = None
    sector: Optional[str] = None
    technologies: List[str] = Field(default_factory=list)
    images: List[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

    @field_validator("technologies", "images", mode="before")
    @classmethod
    def parse_json_list(cls, v: Any) -> List[str]:
        """Parse JSON text from the database into a list of strings."""
        if isinstance(v, str):
            try:
                parsed = json.loads(v)
                if isinstance(parsed, list):
                    return parsed
            except (json.JSONDecodeError, TypeError):
                return []
        if v is None:
            return []
        return v
