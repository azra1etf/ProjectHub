from sqlalchemy import Column, Integer, String, Date, Enum as SqlEnum

from app.core.database import Base

import enum

class UserRole(str, enum.Enum):
    ADMIN = "admin"
    TEAMLEAD="teamlead"
    EMPLOYEE = "employee"

class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    position = Column(String, nullable=False)
    hire_date = Column(Date, nullable=False)
    role = Column(SqlEnum(UserRole), nullable=False, default=UserRole.EMPLOYEE.value)
    status = Column(SqlEnum(UserStatus), nullable=False, default=UserStatus.ACTIVE.value)
    