from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.routers import blogs, reviews, projects, images, contact, chat
from app.middleware.error_handler import register_error_handlers

app = FastAPI(
    title="Guru Tech API",
    version="1.0.0",
    description="Public API gateway for Guru Technology",
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers with /api/v1/ prefix
app.include_router(blogs.router, prefix="/api/v1/blogs", tags=["blogs"])
app.include_router(reviews.router, prefix="/api/v1/reviews", tags=["reviews"])
app.include_router(projects.router, prefix="/api/v1/projects", tags=["projects"])
app.include_router(images.router, prefix="/api/v1/images", tags=["images"])
app.include_router(contact.router, prefix="/api/v1/contact", tags=["contact"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])

# Global error handling
register_error_handlers(app)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/")
def service_info():
    return {
        "service": "guru-tech-api",
        "status": "healthy",
        "docs": "/docs",
    }
