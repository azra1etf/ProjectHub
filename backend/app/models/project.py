from sqlalchemy import Column, Integer, String, Date, Enum as SqlEnum

from app.core.database import Base

import enum

class ProjectStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    COMPLETED = "completed"

class PriorityLevel(str, enum.Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    client_company = Column(String, nullable=False)
    topic = Column(String, nullable=False)
    description = Column(String, nullable=True)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    location = Column(String, nullable=False)
    priority = Column(SqlEnum(PriorityLevel), nullable=False, default=PriorityLevel.MEDIUM.value)
    status = Column(SqlEnum(ProjectStatus), nullable=False, default=ProjectStatus.ACTIVE.value)