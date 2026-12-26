from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class TrainingCandidateCreate(BaseModel):
    feedback_ids: list[UUID] = Field(min_length=1, max_length=500)


class TrainingRunResponse(BaseModel):
    id: UUID
    status: str
    feedback_count: int
    artifact_uri: str | None = None
    evaluation: dict | None = None
    created_at: datetime
