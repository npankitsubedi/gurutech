from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.image import ImageResponse
from app.crud.image import validate_image, save_image, get_image, get_all_images, delete_image
import os

router = APIRouter()


@router.get("/", response_model=list[ImageResponse])
def list_images(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_images(db, skip=skip, limit=limit)


@router.get("/{image_id}", response_model=ImageResponse)
def read_image_metadata(image_id: str, db: Session = Depends(get_db)):
    image = get_image(db, image_id)
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    return image


@router.get("/{image_id}/download")
def download_image(image_id: str, db: Session = Depends(get_db)):
    image = get_image(db, image_id)
    if not image:
        raise HTTPException(status_code=404, detail="Image not found")
    if not os.path.exists(image.storage_path):
        raise HTTPException(status_code=404, detail="Image file not found on disk")
    return FileResponse(
        path=image.storage_path,
        media_type=image.content_type,
        filename=image.original_name,
    )


@router.post("/", response_model=ImageResponse, status_code=201)
async def upload_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await validate_image(file)
    image = save_image(db, file, content)
    return image


@router.delete("/{image_id}", status_code=204)
def delete_image_endpoint(image_id: str, db: Session = Depends(get_db)):
    if not delete_image(db, image_id):
        raise HTTPException(status_code=404, detail="Image not found")
