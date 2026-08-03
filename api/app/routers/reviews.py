from fastapi import APIRouter
from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from app.services.backend_client import backend_client

router = APIRouter()


@router.get("/", response_model=list[ReviewResponse])
async def list_reviews(skip: int = 0, limit: int = 100):
    """List all reviews with pagination."""
    return await backend_client.get_reviews(skip=skip, limit=limit)


@router.post("/", response_model=ReviewResponse, status_code=201)
async def create_review(data: ReviewCreate):
    """Create a new review."""
    return await backend_client.create_review(data.model_dump())


@router.get("/{review_id}", response_model=ReviewResponse)
async def get_review(review_id: str):
    """Get a review by its ID."""
    return await backend_client.get_review(review_id)


@router.put("/{review_id}", response_model=ReviewResponse)
async def update_review(review_id: str, data: ReviewUpdate):
    """Update a review by ID."""
    return await backend_client.update_review(review_id, data.model_dump(exclude_unset=True))


@router.delete("/{review_id}", status_code=204)
async def delete_review(review_id: str):
    """Delete a review by ID."""
    await backend_client.delete_review(review_id)
