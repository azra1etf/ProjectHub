from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1.dependencies import get_current_user
from app.core.database import get_db
from app.schemas.projectassignment import ProjectAssignmentCreate, ProjectAssignmentOut, ProjectAssignmentUpdate
from app.services import projectassignment_service
from app.models.projectassignment import ProjectAssignment as ProjectAssignmentModel
from app.models.user import User as UserModel

router = APIRouter(prefix="/assignments", tags=["assignments"])


@router.get("/project/{project_id}", response_model=list[ProjectAssignmentOut])
def list_assignments(project_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return projectassignment_service.list_assignments_for_project(db, project_id, current_user)


@router.post("/", response_model=ProjectAssignmentOut, status_code=status.HTTP_201_CREATED)
def create_assignment(payload: ProjectAssignmentCreate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    assignment = ProjectAssignmentModel(**payload.model_dump())
    return projectassignment_service.create_assignment(db, assignment, current_user)


@router.put("/{assignment_id}", response_model=ProjectAssignmentOut)
def update_assignment(assignment_id: int, payload: ProjectAssignmentUpdate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return projectassignment_service.update_assignment(db, assignment_id, payload.model_dump(exclude_none=True), current_user)


@router.delete("/{assignment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_assignment(assignment_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    projectassignment_service.delete_assignment(db, assignment_id, current_user)
    return None
