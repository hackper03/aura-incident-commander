from fastapi import FastAPI

from backend.app.api.v1.health import router as health_router
from backend.app.core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered DevOps and SRE incident investigation platform",
    version=settings.APP_VERSION,
)


@app.get("/")
async def root():
    return {
        "application": settings.APP_NAME,
        "status": "running",
        "version": settings.APP_VERSION,
    }


app.include_router(health_router, prefix="/api/v1")