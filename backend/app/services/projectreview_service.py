from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.repositories import projectreview_repository as repo
from app.models.project import Project, ProjectStatus
from app.models.projectassignment import ProjectAssignment
from app.models.user import User, UserRole
from app.models.projectreview import ProjectReview


def create_project_review(db: Session, review_data) -> ProjectReview:
    # review_data is expected to be a Pydantic model with attributes matching fields
    # Business rule: project must exist and be completed
    project = db.query(Project).filter(Project.id == review_data.project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    if project.status != ProjectStatus.COMPLETED:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Project is not completed")

    # reviewer must exist and be teamlead
    reviewer = db.query(User).filter(User.id == review_data.reviewer_id).first()
    if not reviewer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reviewer not found")
    if reviewer.role != UserRole.TEAMLEAD:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only team leads can create reviews")

    # reviewer must be assigned to the project
    assignment = (
        db.query(ProjectAssignment)
        .filter(ProjectAssignment.project_id == review_data.project_id, ProjectAssignment.user_id == reviewer.id)
        .first()
    )
    if not assignment:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Reviewer is not assigned to the project")

    # cannot review self
    if review_data.reviewer_id == review_data.reviewed_user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Reviewer cannot review themselves")

    # reviewed user must exist
    reviewed_user = db.query(User).filter(User.id == review_data.reviewed_user_id).first()
    if not reviewed_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reviewed user not found")

    # uniqueness: only one review per project per reviewed user
    existing = repo.get_review_by_project_and_user(db, review_data.project_id, review_data.reviewed_user_id)
    if existing:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="A review for this user on this project already exists")

    # ratings validation is handled by schema

    review = ProjectReview(
        project_id=review_data.project_id,
        reviewer_id=review_data.reviewer_id,
        reviewed_user_id=review_data.reviewed_user_id,
        technical_skills_rating=review_data.technical_skills_rating,
        code_quality_rating=review_data.code_quality_rating,
        communication_rating=review_data.communication_rating,
        teamwork_rating=review_data.teamwork_rating,
        responsibility_rating=review_data.responsibility_rating,
        problem_solving_rating=review_data.problem_solving_rating,
        time_management_rating=review_data.time_management_rating,
        comment=review_data.comment,
    )

    return repo.create_review(db, review)


def get_review(db: Session, review_id: int, current_user: User):
    review = repo.get_review_by_id(db, review_id)
    if not review:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Review not found")

    # viewing rules
    if current_user.role == UserRole.ADMIN:
        return review
    if current_user.role == UserRole.TEAMLEAD and review.reviewer_id == current_user.id:
        return review
    if review.reviewed_user_id == current_user.id:
        return review

    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this review")


def list_reviews_for_project(db: Session, project_id: int, current_user: User):
    reviews = repo.list_reviews_by_project(db, project_id)
    # filter based on viewing rules
    if current_user.role == UserRole.ADMIN:
        return reviews

    filtered = []
    for r in reviews:
        if r.reviewed_user_id == current_user.id:
            filtered.append(r)
        elif current_user.role == UserRole.TEAMLEAD and r.reviewer_id == current_user.id:
            filtered.append(r)

    return filtered
