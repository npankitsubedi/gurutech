import uuid
import os
from pathlib import Path
from fastapi import UploadFile, HTTPException
from sqlalchemy.orm import Session
from app.models.image import Image
from app.config import settings

STORAGE_DIR = Path("storage/images")


async def validate_image(file: UploadFile) -> bytes:
    """Validate image type and size, return file content."""
    if file.content_type not in settings.allowed_image_types:
        raise HTTPException(
            status_code=400,
            detail=f"File type '{file.content_type}' not allowed. Allowed: {settings.allowed_image_types}",
        )

    content = await file.read()
    if len(content) > settings.max_image_size_bytes:
        raise HTTPException(
            status_code=400,
            detail=f"File exceeds maximum size of {settings.max_image_size_bytes // (1024 * 1024)} MB",
        )

    return content


def save_image(db: Session, file: UploadFile, content: bytes) -> Image:
    """Save image to storage and create DB record."""
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    ext = os.path.splitext(file.filename or "file")[1]
    filename = f"{uuid.uuid4()}{ext}"
    storage_path = str(STORAGE_DIR / filename)

    with open(storage_path, "wb") as f:
        f.write(content)

    image = Image(
        filename=filename,
        original_name=file.filename or "unknown",
        content_type=file.content_type or "application/octet-stream",
        size_bytes=len(content),
        storage_path=storage_path,
    )
    db.add(image)
    db.commit()
    db.refresh(image)
    return image


def get_image(db: Session, image_id: str) -> Image | None:
    return db.query(Image).filter(Image.id == image_id).first()


def get_all_images(db: Session, skip: int = 0, limit: int = 100) -> list[Image]:
    return db.query(Image).offset(skip).limit(limit).all()


def delete_image(db: Session, image_id: str) -> bool:
    image = get_image(db, image_id)
    if not image:
        return False
    # Delete file from storage
    if os.path.exists(image.storage_path):
        os.remove(image.storage_path)
    db.delete(image)
    db.commit()
    return True
