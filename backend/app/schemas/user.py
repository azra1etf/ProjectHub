from datetime import date
from pydantic import BaseModel, EmailStr
from app.models.user import UserRole, UserStatus


class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    position: str
    hire_date: date
    role: UserRole = UserRole.EMPLOYEE
    status: UserStatus = UserStatus.ACTIVE


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    position: str | None = None
    hire_date: date | None = None
    role: UserRole | None = None
    status: UserStatus | None = None


class UserOut(UserBase):
    id: int

    class Config:
        from_attributes = True