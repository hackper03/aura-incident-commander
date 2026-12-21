
from fastapi import FastAPI

app = FastAPI(
    title="AURA Incident Commander",
    description="AI-powered DevOps and SRE incident investigation platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "application": "AURA Incident Commander",
        "status": "running",
        "version": "0.1.0",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "aura-backend",
    }
