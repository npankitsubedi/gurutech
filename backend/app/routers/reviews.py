from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from app.crud.review import create_review, get_review, get_all_reviews, update_review, delete_review

router = APIRouter()


@router.get("/", response_model=list[ReviewResponse])
def list_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all reviews with pagination."""
    reviews = get_all_reviews(db, skip=skip, limit=limit)
    return reviews


@router.post("/", response_model=ReviewResponse, status_code=201)
def create_review_endpoint(review_data: ReviewCreate, db: Session = Depends(get_db)):
    """Create a new review."""
    review = create_review(db, review_data)
    return review


@router.get("/{review_id}", response_model=ReviewResponse)
def read_review(review_id: str, db: Session = Depends(get_db)):
    """Get a review by its ID."""
    review = get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail=f"Review with id '{review_id}' not found")
    return review


@router.put("/{review_id}", response_model=ReviewResponse)
def update_review_endpoint(review_id: str, review_data: ReviewUpdate, db: Session = Depends(get_db)):
    """Update a review by ID."""
    review = update_review(db, review_id, review_data)
    if not review:
        raise HTTPException(status_code=404, detail=f"Review with id '{review_id}' not found")
    return review


@router.delete("/{review_id}", status_code=204)
def delete_review_endpoint(review_id: str, db: Session = Depends(get_db)):
    """Delete a review by ID."""
    if not delete_review(db, review_id):
        raise HTTPException(status_code=404, detail=f"Review with id '{review_id}' not found")
