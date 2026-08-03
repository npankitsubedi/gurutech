from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import Base, engine
from app.routers import blogs, reviews, projects, images

# Import models so they register with Base.metadata
from app.models import Blog, Review, Project, Image  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables on startup
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="Guru Tech Backend",
    version="1.0.0",
    description="Content management service for Guru Technology",
    lifespan=lifespan,
)

# Include routers
app.include_router(blogs.router, prefix="/blogs", tags=["blogs"])
app.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
app.include_router(projects.router, prefix="/projects", tags=["projects"])
app.include_router(images.router, prefix="/images", tags=["images"])


@app.get("/health")
def health_check():
    """Health check endpoint for service monitoring."""
    return {"status": "healthy"}
