from pydantic import BaseModel, Field


class DiagnosisRequest(BaseModel):
    image_id: str
    crop_type: str | None = None
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)


class DiagnosisCandidate(BaseModel):
    code: str
    label: str
    category: str
    confidence: float = Field(ge=0, le=1)


class DiagnosisResponse(BaseModel):
    diagnosis_id: str
    candidates: list[DiagnosisCandidate]
    likely_diagnosis: DiagnosisCandidate | None
    human_review_required: bool = True
    treatment_status: str = "pending-expert-vetting"
    disclaimer: str = "AI-assisted result; verify with a qualified agronomist before applying treatment."
