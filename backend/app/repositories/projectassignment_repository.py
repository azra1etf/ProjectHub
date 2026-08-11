from sqlalchemy.orm import Session

from app.models.projectassignment import ProjectAssignment


def get_assignment(db: Session, assignment_id: int) -> ProjectAssignment | None:
    return db.query(ProjectAssignment).filter(ProjectAssignment.id == assignment_id).first()


def list_assignments(db: Session) -> list[ProjectAssignment]:
    return db.query(ProjectAssignment).all()


def list_assignments_for_project(db: Session, project_id: int) -> list[ProjectAssignment]:
    return db.query(ProjectAssignment).filter(ProjectAssignment.project_id == project_id).all()


def list_assignments_for_user(db: Session, user_id: int) -> list[ProjectAssignment]:
    return db.query(ProjectAssignment).filter(ProjectAssignment.user_id == user_id).all()


def create_assignment(db: Session, assignment: ProjectAssignment) -> ProjectAssignment:
    db.add(assignment)
    db.commit()
    db.refresh(assignment)
    return assignment


def update_assignment(db: Session, assignment_id: int, changes: dict) -> ProjectAssignment | None:
    assignment = get_assignment(db, assignment_id)
    if not assignment:
        return None
    for key, value in changes.items():
        setattr(assignment, key, value)
    db.commit()
    db.refresh(assignment)
    return assignment


def delete_assignment(db: Session, assignment_id: int) -> bool:
    assignment = get_assignment(db, assignment_id)
    if not assignment:
        return False
    db.delete(assignment)
    db.commit()
    return True
