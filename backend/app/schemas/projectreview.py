from datetime import datetime
from pydantic import BaseModel, Field, validator, computed_field


class ProjectReviewBase(BaseModel):
    project_id: int
    reviewer_id: int
    reviewed_user_id: int

    technical_skills_rating: int = Field(..., ge=1, le=5)
    code_quality_rating: int = Field(..., ge=1, le=5)
    communication_rating: int = Field(..., ge=1, le=5)
    teamwork_rating: int = Field(..., ge=1, le=5)
    responsibility_rating: int = Field(..., ge=1, le=5)
    problem_solving_rating: int = Field(..., ge=1, le=5)
    time_management_rating: int = Field(..., ge=1, le=5)

    comment: str | None = None

    @validator(
        "technical_skills_rating",
        "code_quality_rating",
        "communication_rating",
        "teamwork_rating",
        "responsibility_rating",
        "problem_solving_rating",
        "time_management_rating",
    )
    def check_rating_range(cls, v):
        if v < 1 or v > 5:
            raise ValueError("rating must be between 1 and 5")
        return v


class ProjectReviewCreate(ProjectReviewBase):
    pass


class ProjectReviewOut(ProjectReviewBase):
    id: int
    created_at: datetime

    @computed_field
    def overall_rating(self) -> float:
        total = (
            self.technical_skills_rating
            + self.code_quality_rating
            + self.communication_rating
            + self.teamwork_rating
            + self.responsibility_rating
            + self.problem_solving_rating
            + self.time_management_rating
        )
        return round(total / 7.0, 2)

    class Config:
        from_attributes = True
