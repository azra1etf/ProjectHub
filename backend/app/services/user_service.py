from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User, UserRole
from app.repositories import user_repository as repo


def get_user_profile(db: Session, user_id: int, current_user: User) -> User:
    user = repo.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    if current_user.role == UserRole.ADMIN:
        return user

    if current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    return user


def list_all_users(db: Session, current_user: User) -> list[User]:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")
    return repo.list_users(db)


def create_user(db: Session, user: User) -> User:
    return repo.create_user(db, user)


def update_user_profile(db: Session, user_id: int, changes: dict, current_user: User) -> User:
    if current_user.role != UserRole.ADMIN and current_user.id != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

    user = repo.update_user(db, user_id, changes)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user
