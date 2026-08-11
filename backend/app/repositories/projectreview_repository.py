from sqlalchemy.orm import Session
from typing import List

from app.models.projectreview import ProjectReview


def create_review(db: Session, review: ProjectReview) -> ProjectReview:
    db.add(review)
    db.commit()
    db.refresh(review)
    return review


def get_review_by_id(db: Session, review_id: int) -> ProjectReview | None:
    return db.query(ProjectReview).filter(ProjectReview.id == review_id).first()


def get_review_by_project_and_user(db: Session, project_id: int, reviewed_user_id: int) -> ProjectReview | None:
    return (
        db.query(ProjectReview)
        .filter(
            ProjectReview.project_id == project_id,
            ProjectReview.reviewed_user_id == reviewed_user_id,
        )
        .first()
    )


def list_reviews_by_project(db: Session, project_id: int) -> List[ProjectReview]:
    return db.query(ProjectReview).filter(ProjectReview.project_id == project_id).all()


def list_reviews_by_reviewer(db: Session, reviewer_id: int) -> List[ProjectReview]:
    return db.query(ProjectReview).filter(ProjectReview.reviewer_id == reviewer_id).all()


def list_reviews_by_user(db: Session, user_id: int) -> List[ProjectReview]:
    return db.query(ProjectReview).filter(ProjectReview.reviewed_user_id == user_id).all()
