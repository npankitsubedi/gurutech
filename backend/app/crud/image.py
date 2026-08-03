import os
import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.config import settings
from app.models.image import Image


ALLOWED_CONTENT_TYPES = settings.allowed_image_types
MAX_SIZE_BYTES = settings.max_image_size_bytes


def _validate_image_file(file: UploadFile, content: bytes) -> None:
    """Validate image type and size. Raises HTTPException on failure."""
    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported image format: '{file.content_type}'. "
                f"Allowed: {ALLOWED_CONTENT_TYPES}"
            ),
        )
    if len(content) > MAX_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail=f"File exceeds {MAX_SIZE_BYTES // (1024 * 1024)}MB limit",
        )


def upload(db: Session, file: UploadFile, storage_path: str) -> Image:
    """Upload an image: validate, save to disk, and create DB record.

    Args:
        db: SQLAlchemy session.
        file: The uploaded file from FastAPI.
        storage_path: The directory path where images are stored (e.g., 'backend/storage/images').

    Returns:
        The created Image database record.
    """
    # Read file content (sync - works with sync sessions)
    content = file.file.read()

    # Validate image type and size
    _validate_image_file(file, content)

    # Ensure storage directory exists
    storage_dir = Path(storage_path)
    storage_dir.mkdir(parents=True, exist_ok=True)

    # Generate unique filename preserving extension
    ext = os.path.splitext(file.filename or "file")[1]
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = str(storage_dir / unique_filename)

    # Write file to disk
    with open(file_path, "wb") as f:
        f.write(content)

    # Create DB record
    image = Image(
        filename=file.filename or unique_filename,
        content_type=file.content_type or "application/octet-stream",
        file_path=file_path,
        size_bytes=len(content),
    )
    db.add(image)
    db.commit()
    db.refresh(image)
    return image


def get_by_id(db: Session, image_id: str) -> Image | None:
    """Get image metadata by its UUID."""
    return db.query(Image).filter(Image.id == image_id).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> list[Image]:
    """List all image metadata records with pagination."""
    return db.query(Image).offset(skip).limit(limit).all()


def delete(db: Session, image_id: str, storage_path: str) -> bool:
    """Delete an image: remove file from disk and DB record.

    Args:
        db: SQLAlchemy session.
        image_id: UUID of the image to delete.
        storage_path: Base storage directory (used for reference; actual path is in DB record).

    Returns:
        True if deleted, False if not found.
    """
    image = get_by_id(db, image_id)
    if not image:
        return False

    # Remove file from disk
    if os.path.exists(image.file_path):
        os.remove(image.file_path)

    # Remove DB record
    db.delete(image)
    db.commit()
    return True


# Backward-compatible aliases for existing routers
async def validate_image(file: UploadFile) -> bytes:
    """Async wrapper: validate image type/size and return content bytes.

    Used by the existing router which calls this as an async function.
    """
    content = await file.read()
    _validate_image_file(file, content)
    return content


def save_image(db: Session, file: UploadFile, content: bytes) -> Image:
    """Save image to storage (legacy interface accepting pre-read content).

    Used by the existing router which passes pre-validated content.
    """
    storage_dir = Path("storage/images")
    storage_dir.mkdir(parents=True, exist_ok=True)

    ext = os.path.splitext(file.filename or "file")[1]
    unique_filename = f"{uuid.uuid4()}{ext}"
    file_path = str(storage_dir / unique_filename)

    with open(file_path, "wb") as f:
        f.write(content)

    image = Image(
        filename=file.filename or unique_filename,
        content_type=file.content_type or "application/octet-stream",
        file_path=file_path,
        size_bytes=len(content),
    )
    db.add(image)
    db.commit()
    db.refresh(image)
    return image


get_image = get_by_id
get_all_images = list_all


def delete_image(db: Session, image_id: str) -> bool:
    """Delete image (legacy interface without storage_path param)."""
    return delete(db, image_id, storage_path="storage/images")
