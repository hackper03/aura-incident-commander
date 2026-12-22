from fastapi import APIRouter, status

from backend.app.schemas.incident import IncidentCreate

router = APIRouter(prefix="/incidents", tags=["Incidents"])


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_incident(incident: IncidentCreate):
    return {
        "message": "Incident received successfully",
        "incident": incident.model_dump(),
    }
