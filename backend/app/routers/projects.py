from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.crud.project import (
    create_project,
    get_project,
    get_project_by_slug,
    get_all_projects,
    update_project,
    delete_project,
)

router = APIRouter()


@router.get("/", response_model=list[ProjectResponse])
def list_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """List all projects with pagination."""
    projects = get_all_projects(db, skip=skip, limit=limit)
    return projects


@router.post("/", response_model=ProjectResponse, status_code=201)
def create_project_endpoint(project_data: ProjectCreate, db: Session = Depends(get_db)):
    """Create a new project."""
    project = create_project(db, project_data)
    return project


@router.get("/slug/{slug}", response_model=ProjectResponse)
def read_project_by_slug(slug: str, db: Session = Depends(get_db)):
    """Get a project by its URL slug."""
    project = get_project_by_slug(db, slug)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project with slug '{slug}' not found")
    return project


@router.get("/{project_id}", response_model=ProjectResponse)
def read_project(project_id: str, db: Session = Depends(get_db)):
    """Get a project by its ID."""
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project with id '{project_id}' not found")
    return project


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project_endpoint(project_id: str, project_data: ProjectUpdate, db: Session = Depends(get_db)):
    """Update a project by ID."""
    project = update_project(db, project_id, project_data)
    if not project:
        raise HTTPException(status_code=404, detail=f"Project with id '{project_id}' not found")
    return project


@router.delete("/{project_id}", status_code=204)
def delete_project_endpoint(project_id: str, db: Session = Depends(get_db)):
    """Delete a project by ID."""
    if not delete_project(db, project_id):
        raise HTTPException(status_code=404, detail=f"Project with id '{project_id}' not found")
