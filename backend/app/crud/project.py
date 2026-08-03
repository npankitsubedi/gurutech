from sqlalchemy.orm import Session
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


def create_project(db: Session, project_data: ProjectCreate) -> Project:
    project = Project(
        title=project_data.title,
        description=project_data.description,
        client=project_data.client,
        status=project_data.status,
        technologies=",".join(project_data.technologies),
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def get_project(db: Session, project_id: str) -> Project | None:
    return db.query(Project).filter(Project.id == project_id).first()


def get_all_projects(db: Session, skip: int = 0, limit: int = 100) -> list[Project]:
    return db.query(Project).offset(skip).limit(limit).all()


def update_project(db: Session, project_id: str, project_data: ProjectUpdate) -> Project | None:
    project = get_project(db, project_id)
    if not project:
        return None
    update_data = project_data.model_dump(exclude_unset=True)
    if "technologies" in update_data and update_data["technologies"] is not None:
        update_data["technologies"] = ",".join(update_data["technologies"])
    for key, value in update_data.items():
        setattr(project, key, value)
    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project_id: str) -> bool:
    project = get_project(db, project_id)
    if not project:
        return False
    db.delete(project)
    db.commit()
    return True
