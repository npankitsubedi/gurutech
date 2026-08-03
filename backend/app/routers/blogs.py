from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.blog import BlogCreate, BlogUpdate, BlogResponse
from app.crud.blog import (
    create_blog,
    get_blog,
    get_blog_by_slug,
    get_all_blogs,
    update_blog,
    delete_blog,
)

router = APIRouter()


@router.get("/", response_model=list[BlogResponse])
def list_blogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all blog posts with pagination."""
    blogs = get_all_blogs(db, skip=skip, limit=limit)
    return blogs


@router.post("/", response_model=BlogResponse, status_code=201)
def create_blog_endpoint(blog_data: BlogCreate, db: Session = Depends(get_db)):
    """Create a new blog post."""
    blog = create_blog(db, blog_data)
    return blog


@router.get("/slug/{slug}", response_model=BlogResponse)
def read_blog_by_slug(slug: str, db: Session = Depends(get_db)):
    """Get a blog post by its URL slug."""
    blog = get_blog_by_slug(db, slug)
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog with slug '{slug}' not found")
    return blog


@router.get("/{blog_id}", response_model=BlogResponse)
def read_blog(blog_id: str, db: Session = Depends(get_db)):
    """Get a blog post by its ID."""
    blog = get_blog(db, blog_id)
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog with id '{blog_id}' not found")
    return blog


@router.put("/{blog_id}", response_model=BlogResponse)
def update_blog_endpoint(blog_id: str, blog_data: BlogUpdate, db: Session = Depends(get_db)):
    """Update a blog post by ID."""
    blog = update_blog(db, blog_id, blog_data)
    if not blog:
        raise HTTPException(status_code=404, detail=f"Blog with id '{blog_id}' not found")
    return blog


@router.delete("/{blog_id}", status_code=204)
def delete_blog_endpoint(blog_id: str, db: Session = Depends(get_db)):
    """Delete a blog post by ID."""
    if not delete_blog(db, blog_id):
        raise HTTPException(status_code=404, detail=f"Blog with id '{blog_id}' not found")
