from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import require_role
from app.core.database import get_db_session
from app.models import Diagnosis, Feedback, TrainingRun
from app.schemas.training import TrainingCandidateCreate, TrainingRunResponse

router = APIRouter(prefix="/feedback-training", tags=["model-feedback"])


@router.post("/candidate", response_model=TrainingRunResponse, status_code=status.HTTP_201_CREATED)
async def register_candidate(
    payload: TrainingCandidateCreate,
    db: AsyncSession = Depends(get_db_session),
    identity: dict = Depends(require_role("agronomist", "admin")),
):
    requested_ids = list(dict.fromkeys(payload.feedback_ids))
    result = await db.execute(select(Feedback).where(Feedback.id.in_(requested_ids)))
    feedback_records = result.scalars().all()
    if len(feedback_records) != len(requested_ids):
        raise HTTPException(status_code=404, detail="One or more feedback records were not found")

    not_approved = [str(item.id) for item in feedback_records if item.status != "approved"]
    if not_approved:
        raise HTTPException(status_code=409, detail="Only expert-approved feedback can enter a training candidate")

    diagnosis_ids = list({item.diagnosis_id for item in feedback_records})
    diagnosis_result = await db.execute(select(Diagnosis).where(Diagnosis.id.in_(diagnosis_ids)))
    diagnoses = {item.id: item for item in diagnosis_result.scalars().all()}

    manifest = []
    labels_by_image = {}
    for feedback in feedback_records:
        diagnosis = diagnoses.get(feedback.diagnosis_id)
        if diagnosis is None:
            raise HTTPException(status_code=409, detail="Feedback diagnosis record is missing")
        if feedback.feedback_type == "uncertain":
            raise HTTPException(status_code=422, detail="Uncertain feedback is not eligible for supervised training")
        label = feedback.correct_code if feedback.feedback_type == "incorrect" else diagnosis.predicted_code
        if not label:
            raise HTTPException(status_code=422, detail="Training feedback has no verified label")
        if not diagnosis.image_id:
            raise HTTPException(status_code=422, detail="Diagnosis has no stored image reference")
        previous_label = labels_by_image.setdefault(diagnosis.image_id, label)
        if previous_label != label:
            raise HTTPException(status_code=409, detail="Conflicting approved labels exist for the same image")
        manifest.append({
            "feedback_id": str(feedback.id),
            "diagnosis_id": str(diagnosis.id),
            "image_ref": diagnosis.image_id,
            "label": label,
            "crop_type": diagnosis.crop_type,
            "source_model_version": diagnosis.model_version,
            "feedback_status": "approved",
        })

    run = TrainingRun(
        id=uuid4(),
        status="curated-awaiting-training",
        created_by=identity["subject"],
        feedback_count=len(manifest),
        manifest={"schema_version": 1, "examples": manifest},
    )
    db.add(run)
    await db.commit()
    await db.refresh(run)
    return run


@router.get("/{run_id}", response_model=TrainingRunResponse)
async def get_training_candidate(
    run_id: UUID,
    db: AsyncSession = Depends(get_db_session),
    identity: dict = Depends(require_role("agronomist", "admin", "auditor")),
):
    run = await db.get(TrainingRun, run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="Training candidate not found")
    return run
