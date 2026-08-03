from sqlalchemy.orm import Session

from app.models.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate


def create(db: Session, data: ReviewCreate) -> Review:
    """Create a new review."""
    review = Review(
        reviewer_name=data.reviewer_name,
        company=data.company,
        content=data.content,
        rating=data.rating,
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def get_by_id(db: Session, review_id: str) -> Review | None:
    """Get a review by its UUID."""
    return db.query(Review).filter(Review.id == review_id).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> list[Review]:
    """List all reviews with pagination."""
    return db.query(Review).offset(skip).limit(limit).all()


def update(db: Session, review_id: str, data: ReviewUpdate) -> Review | None:
    """Update a review by ID. Returns None if not found."""
    review = get_by_id(db, review_id)
    if not review:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(review, key, value)
    db.commit()
    db.refresh(review)
    return review


def delete(db: Session, review_id: str) -> bool:
    """Delete a review by ID. Returns False if not found."""
    review = get_by_id(db, review_id)
    if not review:
        return False
    db.delete(review)
    db.commit()
    return True


# Backward-compatible aliases
create_review = create
get_review = get_by_id
get_all_reviews = list_all
update_review = update
delete_review = delete
