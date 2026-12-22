from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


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


class IncidentUpdate(BaseModel):
    severity: Literal["low", "medium", "high", "critical"] | None = None
    status: (
        Literal[
            "open",
            "acknowledged",
            "investigating",
            "resolved",
            "closed",
        ]
        | None
    ) = None

    @model_validator(mode="after")
    def validate_update(self):
        if self.severity is None and self.status is None:
            raise ValueError("At least one field must be provided")
        return self
