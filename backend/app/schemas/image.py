from pydantic import BaseModel
from datetime import datetime


class ImageResponse(BaseModel):
    id: str
    filename: str
    original_name: str
    content_type: str
    size_bytes: int
    uploaded_at: datetime

    class Config:
        from_attributes = True
