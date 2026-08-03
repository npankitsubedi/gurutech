from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.image import ImageResponse
from app.crud.image import validate_image, save_image, get_image, get_all_images, delete_image
import os

router = APIRouter()

# Allowed MIME types for image uploads
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp", "image/gif"}
MAX_SIZE_BYTES = 10 * 1024 * 1024  # 10 MB


@router.get("/", response_model=list[ImageResponse])
def list_images(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all images with pagination."""
    return get_all_images(db, skip=skip, limit=limit)


@router.post("/", response_model=ImageResponse, status_code=201)
async def upload_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Upload an image file. Accepts JPEG, PNG, WebP, GIF only, max 10MB."""
    # Validate content type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported image format: '{file.content_type}'. "
                f"Allowed formats: JPEG, PNG, WebP, GIF"
            ),
        )

    # Read and validate size
    content = await file.read()
    if len(content) > MAX_SIZE_BYTES:
        raise HTTPException(
            status_code=413,
            detail="File exceeds 10MB limit",
        )

    image = save_image(db, file, content)
    return image


@router.get("/{image_id}", response_model=ImageResponse)
def read_image_metadata(image_id: str, db: Session = Depends(get_db)):
    """Get image metadata by its ID."""
    image = get_image(db, image_id)
    if not image:
        raise HTTPException(status_code=404, detail=f"Image with id '{image_id}' not found")
    return image


@router.get("/{image_id}/download")
def download_image(image_id: str, db: Session = Depends(get_db)):
    """Download the image file by its ID."""
    image = get_image(db, image_id)
    if not image:
        raise HTTPException(status_code=404, detail=f"Image with id '{image_id}' not found")
    if not os.path.exists(image.file_path):
        raise HTTPException(status_code=404, detail="Image file not found on disk")
    return FileResponse(
        path=image.file_path,
        media_type=image.content_type,
        filename=image.filename,
    )


@router.delete("/{image_id}", status_code=204)
def delete_image_endpoint(image_id: str, db: Session = Depends(get_db)):
    """Delete an image by its ID."""
    if not delete_image(db, image_id):
        raise HTTPException(status_code=404, detail=f"Image with id '{image_id}' not found")
