from sqlalchemy.orm import Session
from app.models.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate


def create_review(db: Session, review_data: ReviewCreate) -> Review:
    review = Review(
        client_name=review_data.client_name,
        company=review_data.company,
        content=review_data.content,
        rating=review_data.rating,
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def get_review(db: Session, review_id: str) -> Review | None:
    return db.query(Review).filter(Review.id == review_id).first()


def get_all_reviews(db: Session, skip: int = 0, limit: int = 100) -> list[Review]:
    return db.query(Review).offset(skip).limit(limit).all()


def update_review(db: Session, review_id: str, review_data: ReviewUpdate) -> Review | None:
    review = get_review(db, review_id)
    if not review:
        return None
    update_data = review_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(review, key, value)
    db.commit()
    db.refresh(review)
    return review


def delete_review(db: Session, review_id: str) -> bool:
    review = get_review(db, review_id)
    if not review:
        return False
    db.delete(review)
    db.commit()
    return True
