from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.blog import Blog
from app.schemas.blog import BlogCreate, BlogUpdate


def create(db: Session, data: BlogCreate) -> Blog:
    """Create a new blog post."""
    blog = Blog(
        title=data.title,
        slug=data.slug,
        content=data.content,
        author=data.author,
    )
    db.add(blog)
    db.commit()
    db.refresh(blog)
    return blog


def get_by_id(db: Session, blog_id: str) -> Blog | None:
    """Get a blog post by its UUID."""
    return db.query(Blog).filter(Blog.id == blog_id).first()


def get_by_slug(db: Session, slug: str) -> Blog | None:
    """Get a blog post by its URL slug."""
    return db.query(Blog).filter(Blog.slug == slug).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> list[Blog]:
    """List all blog posts with pagination."""
    return db.query(Blog).offset(skip).limit(limit).all()


def update(db: Session, blog_id: str, data: BlogUpdate) -> Blog | None:
    """Update a blog post by ID. Returns None if not found."""
    blog = get_by_id(db, blog_id)
    if not blog:
        return None
    update_data = data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(blog, key, value)
    # Explicitly set updated_at timestamp
    blog.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(blog)
    return blog


def delete(db: Session, blog_id: str) -> bool:
    """Delete a blog post by ID. Returns False if not found."""
    blog = get_by_id(db, blog_id)
    if not blog:
        return False
    db.delete(blog)
    db.commit()
    return True


# Backward-compatible aliases
create_blog = create
get_blog = get_by_id
get_blog_by_slug = get_by_slug
get_all_blogs = list_all
update_blog = update
delete_blog = delete
