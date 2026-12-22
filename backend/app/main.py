import structlog
from fastapi import FastAPI

from backend.app.api.v1.health import router as health_router
from backend.app.api.v1.incidents import router as incidents_router
from backend.app.core.config import settings
from backend.app.core.exceptions import register_exception_handlers
from backend.app.core.logging import configure_logging
from backend.app.middleware.request_id import RequestIDMiddleware
from backend.app.schemas.common import RootResponse

configure_logging()

logger = structlog.get_logger()
logger.info("root_endpoint_accessed")

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered DevOps and SRE incident investigation platform",
    version=settings.APP_VERSION,
)

register_exception_handlers(app)
app.add_middleware(RequestIDMiddleware)


@app.get("/", response_model=RootResponse)
async def root():
    return {
        "application": settings.APP_NAME,
        "status": "running",
        "version": settings.APP_VERSION,
    }


app.include_router(health_router, prefix="/api/v1")
app.include_router(incidents_router, prefix="/api/v1")


# @app.get("/test-error")
# async def test_error():
#     raise Exception("This is a test exception for testing purposes.")
