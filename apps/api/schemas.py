from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class IncidentCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    severity: str = Field(
    default="medium",
    pattern="^(low|medium|high)$"
)


class IncidentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    severity: str
    status: str
    created_at: datetime


class IncidentStatusUpdate(BaseModel):
    status: str = Field(
        pattern="^(open|investigating|resolved)$"
    )
