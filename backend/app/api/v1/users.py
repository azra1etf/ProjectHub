from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.v1.dependencies import get_current_user
from app.core.database import get_db
from app.schemas.user import UserCreate, UserOut, UserUpdate
from app.services import user_service
from app.models.user import User as UserModel

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return user_service.list_all_users(db, current_user)


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return user_service.get_user_profile(db, user_id, current_user)


@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    # Only admin should create users; auth layer to enforce later.
    user = UserModel(**payload.model_dump())
    return user_service.create_user(db, user)


@router.put("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db), current_user: UserModel = Depends(get_current_user)):
    return user_service.update_user_profile(db, user_id, payload.model_dump(exclude_none=True), current_user)
