from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.blog import BlogCreate, BlogUpdate, BlogResponse
from app.crud.blog import create_blog, get_blog, get_all_blogs, update_blog, delete_blog

router = APIRouter()


def _blog_to_response(blog) -> BlogResponse:
    return BlogResponse(
        id=blog.id,
        title=blog.title,
        content=blog.content,
        author=blog.author,
        tags=blog.tags.split(",") if blog.tags else [],
        created_at=blog.created_at,
        updated_at=blog.updated_at,
    )


@router.get("/", response_model=list[BlogResponse])
def list_blogs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    blogs = get_all_blogs(db, skip=skip, limit=limit)
    return [_blog_to_response(b) for b in blogs]


@router.get("/{blog_id}", response_model=BlogResponse)
def read_blog(blog_id: str, db: Session = Depends(get_db)):
    blog = get_blog(db, blog_id)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return _blog_to_response(blog)


@router.post("/", response_model=BlogResponse, status_code=201)
def create_blog_endpoint(blog_data: BlogCreate, db: Session = Depends(get_db)):
    blog = create_blog(db, blog_data)
    return _blog_to_response(blog)


@router.put("/{blog_id}", response_model=BlogResponse)
def update_blog_endpoint(blog_id: str, blog_data: BlogUpdate, db: Session = Depends(get_db)):
    blog = update_blog(db, blog_id, blog_data)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return _blog_to_response(blog)


@router.delete("/{blog_id}", status_code=204)
def delete_blog_endpoint(blog_id: str, db: Session = Depends(get_db)):
    if not delete_blog(db, blog_id):
        raise HTTPException(status_code=404, detail="Blog not found")
