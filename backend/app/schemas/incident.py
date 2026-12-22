from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=200)
    description: str = Field(min_length=10, max_length=5000)
    service_name: str = Field(min_length=2, max_length=100)
    severity: Literal["low", "medium", "high", "critical"]


class IncidentResponse(BaseModel):
    id: int
    title: str
    description: str
    service_name: str
    severity: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
