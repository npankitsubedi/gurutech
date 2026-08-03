from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Literal


class ProjectCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(..., min_length=1)
    client: Optional[str] = Field(None, max_length=100)
    status: Literal["active", "completed", "archived"] = "active"
    technologies: list[str] = Field(default_factory=list)


class ProjectUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, min_length=1)
    client: Optional[str] = Field(None, max_length=100)
    status: Optional[Literal["active", "completed", "archived"]] = None
    technologies: Optional[list[str]] = None


class ProjectResponse(BaseModel):
    id: str
    title: str
    description: str
    client: Optional[str]
    status: str
    technologies: list[str]
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
