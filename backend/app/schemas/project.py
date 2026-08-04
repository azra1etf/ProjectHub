from datetime import date
from pydantic import BaseModel, EmailStr
from app.models.project import ProjectStatus, PriorityLevel


class ProjectBase(BaseModel):
    name: str
    client_company: str
    topic: str
    description: str | None = None
    start_date: date
    end_date: date | None = None
    location: str
    priority: PriorityLevel = PriorityLevel.LOW
    status: ProjectStatus = ProjectStatus.ACTIVE


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    name: str | None = None
    client_company: str | None = None
    topic: str | None = None
    description: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    location: str | None = None
    priority: PriorityLevel | None = None
    status: ProjectStatus | None = None


class ProjectOut(ProjectBase):
    id: int

    class Config:
        from_attributes = True