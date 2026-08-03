from sqlalchemy.orm import Session
from app.models.blog import Blog
from app.schemas.blog import BlogCreate, BlogUpdate


def create_blog(db: Session, blog_data: BlogCreate) -> Blog:
    blog = Blog(
        title=blog_data.title,
        content=blog_data.content,
        author=blog_data.author,
        tags=",".join(blog_data.tags),
    )
    db.add(blog)
    db.commit()
    db.refresh(blog)
    return blog


def get_blog(db: Session, blog_id: str) -> Blog | None:
    return db.query(Blog).filter(Blog.id == blog_id).first()


def get_all_blogs(db: Session, skip: int = 0, limit: int = 100) -> list[Blog]:
    return db.query(Blog).offset(skip).limit(limit).all()


def update_blog(db: Session, blog_id: str, blog_data: BlogUpdate) -> Blog | None:
    blog = get_blog(db, blog_id)
    if not blog:
        return None
    update_data = blog_data.model_dump(exclude_unset=True)
    if "tags" in update_data and update_data["tags"] is not None:
        update_data["tags"] = ",".join(update_data["tags"])
    for key, value in update_data.items():
        setattr(blog, key, value)
    db.commit()
    db.refresh(blog)
    return blog


def delete_blog(db: Session, blog_id: str) -> bool:
    blog = get_blog(db, blog_id)
    if not blog:
        return False
    db.delete(blog)
    db.commit()
    return True
