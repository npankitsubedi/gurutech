from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.crud.project import create_project, get_project, get_all_projects, update_project, delete_project

router = APIRouter()


def _project_to_response(project) -> ProjectResponse:
    return ProjectResponse(
        id=project.id,
        title=project.title,
        description=project.description,
        client=project.client,
        status=project.status,
        technologies=project.technologies.split(",") if project.technologies else [],
        created_at=project.created_at,
        updated_at=project.updated_at,
    )


@router.get("/", response_model=list[ProjectResponse])
def list_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    projects = get_all_projects(db, skip=skip, limit=limit)
    return [_project_to_response(p) for p in projects]


@router.get("/{project_id}", response_model=ProjectResponse)
def read_project(project_id: str, db: Session = Depends(get_db)):
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return _project_to_response(project)


@router.post("/", response_model=ProjectResponse, status_code=201)
def create_project_endpoint(project_data: ProjectCreate, db: Session = Depends(get_db)):
    project = create_project(db, project_data)
    return _project_to_response(project)


@router.put("/{project_id}", response_model=ProjectResponse)
def update_project_endpoint(project_id: str, project_data: ProjectUpdate, db: Session = Depends(get_db)):
    project = update_project(db, project_id, project_data)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return _project_to_response(project)


@router.delete("/{project_id}", status_code=204)
def delete_project_endpoint(project_id: str, db: Session = Depends(get_db)):
    if not delete_project(db, project_id):
        raise HTTPException(status_code=404, detail="Project not found")
