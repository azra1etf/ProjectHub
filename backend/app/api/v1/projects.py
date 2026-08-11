from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1.dependencies import get_current_user
from app.core.database import get_db
from app.schemas.project import ProjectCreate, ProjectOut, ProjectUpdate
from app.services import project_service
from app.models.project import Project as ProjectModel
from app.models.user import User as UserModel

router = APIRouter(prefix="/projects", tags=["projects"])


@router.get("/", response_model=list[ProjectOut])
def list_projects(db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return project_service.list_projects(db, current_user)


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return project_service.get_project_detail(db, project_id, current_user)


@router.post("/", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
def create_project(payload: ProjectCreate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    project = ProjectModel(**payload.model_dump())
    return project_service.create_project(db, project, current_user)


@router.put("/{project_id}", response_model=ProjectOut)
def update_project(project_id: int, payload: ProjectUpdate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return project_service.update_project(db, project_id, payload.model_dump(exclude_none=True), current_user)


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    project_service.delete_project(db, project_id, current_user)
    return None
