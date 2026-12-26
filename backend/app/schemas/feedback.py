from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class FeedbackType(str, Enum):
    CORRECT = "correct"
    INCORRECT = "incorrect"
    UNCERTAIN = "uncertain"


class ExpertFeedbackCreate(BaseModel):
    """User or expert feedback submitted for a diagnosis."""

    diagnosis_id: UUID
    feedback_type: FeedbackType = FeedbackType.INCORRECT
    correct_code: str | None = Field(default=None, max_length=100)
    comments: str = Field(default="", max_length=5000)


class FeedbackResponse(BaseModel):
    id: UUID
    diagnosis_id: UUID
    feedback_type: FeedbackType
    correct_code: str | None
    comments: str
    status: str
    submitted_by: UUID | None
    created_at: datetime


class FeedbackReviewCreate(BaseModel):
    status: str = Field(pattern="^(approved|rejected)$")
    comments: str = Field(default="", max_length=5000)
