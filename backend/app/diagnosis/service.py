from uuid import uuid4

from app.schemas.diagnosis import DiagnosisCandidate, DiagnosisRequest, DiagnosisResponse


async def diagnose_crop(payload: DiagnosisRequest) -> DiagnosisResponse:
    """Placeholder inference pipeline.

    Production implementation must load a versioned model, run preprocessing,
    isolate confidence/calibration, and persist predictions before returning.
    """
    candidate = DiagnosisCandidate(
        code="UNVERIFIED",
        label="Manual inspection required",
        category="unknown",
        confidence=0.0,
    )
    return DiagnosisResponse(
        diagnosis_id=str(uuid4()),
        candidates=[candidate],
        likely_diagnosis=candidate,
        human_review_required=True,
        treatment_status="pending-expert-vetting",
    )
