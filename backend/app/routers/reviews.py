from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.review import ReviewCreate, ReviewUpdate, ReviewResponse
from app.crud.review import create_review, get_review, get_all_reviews, update_review, delete_review

router = APIRouter()


def _review_to_response(review) -> ReviewResponse:
    return ReviewResponse(
        id=review.id,
        client_name=review.client_name,
        company=review.company,
        content=review.content,
        rating=review.rating,
        created_at=review.created_at,
    )


@router.get("/", response_model=list[ReviewResponse])
def list_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    reviews = get_all_reviews(db, skip=skip, limit=limit)
    return [_review_to_response(r) for r in reviews]


@router.get("/{review_id}", response_model=ReviewResponse)
def read_review(review_id: str, db: Session = Depends(get_db)):
    review = get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return _review_to_response(review)


@router.post("/", response_model=ReviewResponse, status_code=201)
def create_review_endpoint(review_data: ReviewCreate, db: Session = Depends(get_db)):
    review = create_review(db, review_data)
    return _review_to_response(review)


@router.put("/{review_id}", response_model=ReviewResponse)
def update_review_endpoint(review_id: str, review_data: ReviewUpdate, db: Session = Depends(get_db)):
    review = update_review(db, review_id, review_data)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return _review_to_response(review)


@router.delete("/{review_id}", status_code=204)
def delete_review_endpoint(review_id: str, db: Session = Depends(get_db)):
    if not delete_review(db, review_id):
        raise HTTPException(status_code=404, detail="Review not found")
