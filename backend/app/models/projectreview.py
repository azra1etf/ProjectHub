from sqlalchemy import Column, Integer, DateTime, Text
from sqlalchemy.sql import func

from app.core.database import Base


class ProjectReview(Base):
    __tablename__ = "project_reviews"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, nullable=False)
    reviewer_id = Column(Integer, nullable=False)
    reviewed_user_id = Column(Integer, nullable=False)

    technical_skills_rating = Column(Integer, nullable=False)
    code_quality_rating = Column(Integer, nullable=False)
    communication_rating = Column(Integer, nullable=False)
    teamwork_rating = Column(Integer, nullable=False)
    responsibility_rating = Column(Integer, nullable=False)
    problem_solving_rating = Column(Integer, nullable=False)
    time_management_rating = Column(Integer, nullable=False)

    comment = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
