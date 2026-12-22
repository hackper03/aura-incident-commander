from typing import Literal

from pydantic import BaseModel, Field


class IncidentCreate(BaseModel):
    title: str = Field(min_length=5, max_length=200)
    description: str = Field(min_length=10, max_length=5000)
    service_name: str = Field(min_length=2, max_length=100)
    severity: Literal["low", "medium", "high", "critical"]
