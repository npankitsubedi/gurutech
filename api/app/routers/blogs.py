from fastapi import APIRouter
from app.schemas.blog import BlogCreate, BlogUpdate, BlogResponse
from app.services.backend_client import backend_client

router = APIRouter()


@router.get("/", response_model=list[BlogResponse])
async def list_blogs(skip: int = 0, limit: int = 100):
    """List all blog posts with pagination."""
    return await backend_client.get_blogs(skip=skip, limit=limit)


@router.post("/", response_model=BlogResponse, status_code=201)
async def create_blog(data: BlogCreate):
    """Create a new blog post."""
    return await backend_client.create_blog(data.model_dump())


@router.get("/slug/{slug}", response_model=BlogResponse)
async def get_blog_by_slug(slug: str):
    """Get a blog post by its URL slug."""
    return await backend_client.get_blog_by_slug(slug)


@router.get("/{blog_id}", response_model=BlogResponse)
async def get_blog(blog_id: str):
    """Get a blog post by its ID."""
    return await backend_client.get_blog(blog_id)


@router.put("/{blog_id}", response_model=BlogResponse)
async def update_blog(blog_id: str, data: BlogUpdate):
    """Update a blog post by ID."""
    return await backend_client.update_blog(blog_id, data.model_dump(exclude_unset=True))


@router.delete("/{blog_id}", status_code=204)
async def delete_blog(blog_id: str):
    """Delete a blog post by ID."""
    await backend_client.delete_blog(blog_id)
