from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.projectassignment import ProjectAssignment, ProjectAssignmentStatus
from app.models.user import User, UserRole
from app.repositories import projectassignment_repository as repo
from app.repositories import project_repository as project_repo


def list_assignments_for_project(db: Session, project_id: int, current_user: User) -> list[ProjectAssignment]:
    if current_user.role == UserRole.ADMIN:
        return repo.list_assignments_for_project(db, project_id)

    if current_user.role == UserRole.TEAMLEAD:
        # TeamLead can view assignments for projects they are assigned to
        own_assignment = (
            db.query(ProjectAssignment)
            .filter(ProjectAssignment.project_id == project_id, ProjectAssignment.user_id == current_user.id)
            .first()
        )
        if own_assignment:
            return repo.list_assignments_for_project(db, project_id)

    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")


def create_assignment(db: Session, assignment: ProjectAssignment, current_user: User) -> ProjectAssignment:
    if current_user.role not in (UserRole.ADMIN, UserRole.TEAMLEAD):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    project = project_repo.get_project(db, assignment.project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")

    if current_user.role == UserRole.TEAMLEAD:
        own_assignment = (
            db.query(ProjectAssignment)
            .filter(ProjectAssignment.project_id == assignment.project_id, ProjectAssignment.user_id == current_user.id)
            .first()
        )
        if not own_assignment:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    return repo.create_assignment(db, assignment)


def update_assignment(db: Session, assignment_id: int, changes: dict, current_user: User) -> ProjectAssignment:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can update assignments")

    assignment = repo.update_assignment(db, assignment_id, changes)
    if not assignment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assignment not found")
    return assignment


def delete_assignment(db: Session, assignment_id: int, current_user: User) -> None:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only admin can remove assignments")
    if not repo.delete_assignment(db, assignment_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Assignment not found")
