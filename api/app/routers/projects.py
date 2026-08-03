from fastapi import APIRouter
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.services.backend_client import backend_client

router = APIRouter()


@router.get("/", response_model=list[ProjectResponse])
async def list_projects(skip: int = 0, limit: int = 100):
    """List all projects with pagination."""
    return await backend_client.get_projects(skip=skip, limit=limit)


@router.post("/", response_model=ProjectResponse, status_code=201)
async def create_project(data: ProjectCreate):
    """Create a new project."""
    return await backend_client.create_project(data.model_dump())


@router.get("/slug/{slug}", response_model=ProjectResponse)
async def get_project_by_slug(slug: str):
    """Get a project by its URL slug."""
    return await backend_client.get_project_by_slug(slug)


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str):
    """Get a project by its ID."""
    return await backend_client.get_project(project_id)


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: str, data: ProjectUpdate):
    """Update a project by ID."""
    return await backend_client.update_project(project_id, data.model_dump(exclude_unset=True))


@router.delete("/{project_id}", status_code=204)
async def delete_project(project_id: str):
    """Delete a project by ID."""
    await backend_client.delete_project(project_id)
