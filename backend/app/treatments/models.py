from datetime import datetime

from pydantic import BaseModel, Field


class TreatmentOption(BaseModel):
    name: str
    active_ingredient: str
    dosage: str
    application_method: str
    safety_warnings: list[str]
    withdrawal_period: str | None = None
    regulatory_region: str


class VettingRecord(BaseModel):
    diagnosis_code: str
    treatment_options: list[TreatmentOption]
    status: str = "draft"
    reviewed_by: str | None = None
    reviewed_at: datetime | None = None

    def is_released(self) -> bool:
        return self.status == "approved" and self.reviewed_by is not None
