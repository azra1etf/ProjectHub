from datetime import date
from pydantic import BaseModel
from app.models.projectassignment import AssignmentRole, ProjectAssignmentStatus

class ProjectAssignmentBase(BaseModel):
    project_id: int
    user_id: int
    role: AssignmentRole
    status: ProjectAssignmentStatus = ProjectAssignmentStatus.ASSIGNED

class ProjectAssignmentCreate(ProjectAssignmentBase):
    pass

class ProjectAssignmentUpdate(BaseModel):
    role: AssignmentRole | None = None
    status: ProjectAssignmentStatus | None = ProjectAssignmentStatus.IN_PROGRESS

class ProjectAssignmentOut(ProjectAssignmentBase):
    id: int

    class Config:
        from_attributes = True