from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime


class ImageResponse(BaseModel):
    """Response schema for image file metadata."""

    model_config = ConfigDict(from_attributes=True)

    id: str
    filename: str
    content_type: str = Field(..., description="MIME type (e.g., image/jpeg, image/png)")
    file_path: str = Field(..., description="Relative path in storage/images/")
    size_bytes: int = Field(..., ge=0, description="File size in bytes")
    created_at: datetime
