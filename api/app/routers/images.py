from fastapi import APIRouter, UploadFile, File
from app.schemas.image import ImageResponse
from app.services.backend_client import backend_client

router = APIRouter()


@router.get("/", response_model=list[ImageResponse])
async def list_images(skip: int = 0, limit: int = 100):
    """List all images with pagination."""
    return await backend_client.get_images(skip=skip, limit=limit)


@router.post("/", response_model=ImageResponse, status_code=201)
async def upload_image(file: UploadFile = File(...)):
    """Upload a new image file to the Backend."""
    content = await file.read()
    return await backend_client.upload_image(
        file_content=content,
        filename=file.filename or "unknown",
        content_type=file.content_type or "application/octet-stream",
    )


@router.get("/{image_id}", response_model=ImageResponse)
async def get_image(image_id: str):
    """Get image metadata by its ID."""
    return await backend_client.get_image(image_id)


@router.delete("/{image_id}", status_code=204)
async def delete_image(image_id: str):
    """Delete an image by ID."""
    await backend_client.delete_image(image_id)
