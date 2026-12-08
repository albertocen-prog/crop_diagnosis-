from pydantic import BaseModel, Field


class ExpertFeedbackCreate(BaseModel):
    diagnosis_id: str
    correct_code: str | None = None
    incorrect: bool = False
    comments: str = Field(max_length=5000)
    reviewer_id: str
