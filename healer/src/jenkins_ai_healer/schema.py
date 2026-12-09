from typing import Literal
from pydantic import BaseModel, Field


class IncidentReport(BaseModel):
    failed_service: str

    failure_reason: str

    root_cause: str

    severity: Literal["low", "medium", "high", "critical"]

    confidence: float = Field(ge=0, le=1)

    evidence: list[str]

    recommended_action: str