from sqlalchemy import Column, Integer, String, Date, Enum as SqlEnum

from app.core.database import Base

import enum

class AssignmentRole(str, enum.Enum):
    PROJECT_MANAGER = "project_manager"
    LEAD_DEVELOPER = "lead_developer"
    DEVELOPER = "developer"
    QA = "qa"
    DEVOPS = "devops"
    UI_UX_DESIGNER = "ui_ux_designer"
    BUSINESS_ANALYST = "business_analyst"
    SCRUM_MASTER = "scrum_master"

class ProjectAssignmentStatus(str, enum.Enum):
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ON_HOLD = "on_hold"
    CANCELLED = "cancelled"

class ProjectAssignment(Base):
    __tablename__ = "project_assignments"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, nullable=False)
    user_id = Column(Integer, nullable=False)
    role = Column(SqlEnum(AssignmentRole), nullable=False)
    status = Column(SqlEnum(ProjectAssignmentStatus), nullable=False, default=ProjectAssignmentStatus.ASSIGNED.value)
