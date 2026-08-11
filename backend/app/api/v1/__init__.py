from fastapi import APIRouter

from .projects import router as projects_router
from .project_assignments import router as project_assignments_router
from .project_reviews import router as project_reviews_router
from .users import router as users_router

router = APIRouter(prefix="/v1")
router.include_router(users_router)
router.include_router(projects_router)
router.include_router(project_assignments_router)
router.include_router(project_reviews_router)

__all__ = ["router"]
