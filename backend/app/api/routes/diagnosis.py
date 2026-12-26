from uuid import uuid4

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db_session
from app.models import Diagnosis
from app.schemas.diagnosis import DiagnosisCandidate, DiagnosisRequest, DiagnosisResponse

router = APIRouter(prefix="/diagnosis", tags=["diagnosis"])


@router.post("", response_model=DiagnosisResponse)
async def diagnose(payload: DiagnosisRequest, db: AsyncSession = Depends(get_db_session)):
    return await diagnose_crop(payload, db)


async def diagnose_crop(payload: DiagnosisRequest, db: AsyncSession) -> DiagnosisResponse:
    """Placeholder inference pipeline that persists provenance for later review.

    Replace the candidate generation with the production model inference adapter;
    feedback collection and offline training require this record to exist.
    """
    diagnosis_id = uuid4()
    model_version = "placeholder-v0"
    candidate = DiagnosisCandidate(
        code="UNVERIFIED",
        label="Manual inspection required",
        category="unknown",
        confidence=0.0,
    )
    db.add(Diagnosis(
        id=diagnosis_id,
        image_id=payload.image_id,
        crop_type=payload.crop_type,
        model_version=model_version,
        predicted_code=candidate.code,
        confidence=candidate.confidence,
        human_review_required=True,
    ))
    await db.commit()
    return DiagnosisResponse(
        diagnosis_id=str(diagnosis_id),
        candidates=[candidate],
        likely_diagnosis=candidate,
        human_review_required=True,
        treatment_status="pending-expert-vetting",
    )
