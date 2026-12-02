
from fastapi import APIRouter

from app.core.config import get_settings
from app.models.schemas import HealthResponse


router = APIRouter()


@router.get(
    "/health",
    response_model=HealthResponse,
    tags=["System"]
)
async def health_check():
    """
    Check whether the RoamWise API is running.
    """

    settings = get_settings()

    return HealthResponse(
        status="healthy",
        application=settings.APP_NAME,
        version="1.0.0"
    )
