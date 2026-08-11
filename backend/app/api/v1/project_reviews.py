from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.v1.dependencies import get_current_user
from app.core.database import get_db
from app.schemas.projectreview import ProjectReviewCreate, ProjectReviewOut
from app.services import projectreview_service as service
from app.models.user import User as UserModel

router = APIRouter(prefix="/project-reviews", tags=["project_reviews"])


@router.post("/", response_model=ProjectReviewOut)
def create_review(
    payload: ProjectReviewCreate,
    db: Session = Depends(get_db),
    current_user: UserModel = Depends(get_current_user),
):
    # enforce that header user matches reviewer id
    if current_user.id != payload.reviewer_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You may only create reviews as yourself")

    review = service.create_project_review(db, payload)
    return review


@router.get("/{review_id}", response_model=ProjectReviewOut)
def get_review(review_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    review = service.get_review(db, review_id, current_user)
    return review


@router.get("/project/{project_id}", response_model=list[ProjectReviewOut])
def list_by_project(project_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    reviews = service.list_reviews_for_project(db, project_id, current_user)
    return reviews
