import json
from datetime import datetime, timezone

from sqlalchemy.orm import Session

from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


def create(db: Session, data: ProjectCreate) -> Project:
    """Create a new project."""
    project = Project(
        title=data.title,
        slug=data.slug,
        description=data.description,
        client=data.client,
        sector=data.sector,
        technologies=json.dumps(data.technologies),
        images=json.dumps(data.images),
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def get_by_id(db: Session, project_id: str) -> Project | None:
    """Get a project by its UUID."""
    return db.query(Project).filter(Project.id == project_id).first()


def get_by_slug(db: Session, slug: str) -> Project | None:
    """Get a project by its URL slug."""
    return db.query(Project).filter(Project.slug == slug).first()


def list_all(db: Session, skip: int = 0, limit: int = 100) -> list[Project]:
    """List all projects with pagination."""
    return db.query(Project).offset(skip).limit(limit).all()


def update(db: Session, project_id: str, data: ProjectUpdate) -> Project | None:
    """Update a project by ID. Returns None if not found."""
    project = get_by_id(db, project_id)
    if not project:
        return None
    update_data = data.model_dump(exclude_unset=True)
    # Serialize list fields to JSON text for storage
    if "technologies" in update_data and isinstance(update_data["technologies"], list):
        update_data["technologies"] = json.dumps(update_data["technologies"])
    if "images" in update_data and isinstance(update_data["images"], list):
        update_data["images"] = json.dumps(update_data["images"])
    for key, value in update_data.items():
        setattr(project, key, value)
    # Explicitly set updated_at timestamp
    project.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(project)
    return project


def delete(db: Session, project_id: str) -> bool:
    """Delete a project by ID. Returns False if not found."""
    project = get_by_id(db, project_id)
    if not project:
        return False
    db.delete(project)
    db.commit()
    return True


# Backward-compatible aliases
create_project = create
get_project = get_by_id
get_project_by_slug = get_by_slug
get_all_projects = list_all
update_project = update
delete_project = delete
