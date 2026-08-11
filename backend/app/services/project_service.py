from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.project import Project, ProjectStatus
from app.models.projectassignment import ProjectAssignment
from app.models.user import User, UserRole
from app.repositories import project_repository as repo
from app.repositories import projectassignment_repository as assignment_repo


def get_project_detail(db: Session, project_id: int, current_user: User) -> Project:
    project = repo.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")

    if current_user.role == UserRole.ADMIN:
        return project

    if current_user.role == UserRole.TEAMLEAD:
        assignment = (
            db.query(ProjectAssignment)
            .filter(ProjectAssignment.project_id == project_id, ProjectAssignment.user_id == current_user.id)
            .first()
        )
        if assignment:
            return project

    if current_user.role == UserRole.EMPLOYEE:
        assignment = (
            db.query(ProjectAssignment)
            .filter(ProjectAssignment.project_id == project_id, ProjectAssignment.user_id == current_user.id)
            .first()
        )
        if assignment:
            return project

    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")


def list_projects(db: Session, current_user: User) -> list[Project]:
    if current_user.role == UserRole.ADMIN:
        return repo.list_projects(db)

    if current_user.role in (UserRole.TEAMLEAD, UserRole.EMPLOYEE):
        assignments = assignment_repo.list_assignments_for_user(db, current_user.id)
        project_ids = {assignment.project_id for assignment in assignments}
        return [project for project in repo.list_projects(db) if project.id in project_ids]

    return []


def create_project(db: Session, project: Project, current_user: User) -> Project:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return repo.create_project(db, project)


def update_project(db: Session, project_id: int, changes: dict, current_user: User) -> Project:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    project = repo.update_project(db, project_id, changes)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project


def delete_project(db: Session, project_id: int, current_user: User) -> None:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    if not repo.delete_project(db, project_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
