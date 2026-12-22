import structlog
from fastapi import APIRouter

from backend.app.schemas.common import HealthResponse

router = APIRouter()

logger = structlog.get_logger()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    logger.info("health_check_requested")
    return {
        "status": "healthy",
        "service": "aura-backend",
    }
