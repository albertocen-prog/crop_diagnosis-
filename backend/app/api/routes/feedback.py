import json
from datetime import datetime, timezone
from uuid import UUID, uuid4

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.dependencies import get_current_identity, require_role
from app.core.database import get_db_session
from app.models import AuditEvent, Diagnosis, Feedback
from app.schemas.feedback import ExpertFeedbackCreate, FeedbackResponse, FeedbackReviewCreate

router = APIRouter(prefix="/feedback", tags=["feedback"])


async def _audit(db: AsyncSession, identity: dict, action: str, feedback: Feedback) -> None:
    db.add(AuditEvent(
        id=uuid4(),
        actor_id=identity["subject"],
        action=action,
        entity_type="feedback",
        entity_id=str(feedback.id),
        details=json.dumps({"diagnosis_id": str(feedback.diagnosis_id), "status": feedback.status}),
    ))


@router.post("", response_model=FeedbackResponse, status_code=status.HTTP_201_CREATED)
async def submit_feedback(
    payload: ExpertFeedbackCreate,
    db: AsyncSession = Depends(get_db_session),
    identity: dict = Depends(get_current_identity),
):
    if await db.get(Diagnosis, payload.diagnosis_id) is None:
        raise HTTPException(status_code=404, detail="Diagnosis not found")

    feedback = Feedback(
        id=uuid4(),
        diagnosis_id=payload.diagnosis_id,
        feedback_type=payload.feedback_type.value,
        correct_code=payload.correct_code,
        comments=payload.comments.strip(),
        status="pending",
        submitted_by=identity["subject"],
    )
    db.add(feedback)
    await _audit(db, identity, "feedback_submitted", feedback)
    await db.commit()
    await db.refresh(feedback)
    return feedback


@router.get("/{feedback_id}", response_model=FeedbackResponse)
async def get_feedback(
    feedback_id: UUID,
    db: AsyncSession = Depends(get_db_session),
    identity: dict = Depends(require_role("agronomist", "admin", "auditor")),
):
    feedback = await db.get(Feedback, feedback_id)
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    return feedback


@router.post("/{feedback_id}/review", response_model=FeedbackResponse)
async def review_feedback(
    feedback_id: UUID,
    payload: FeedbackReviewCreate,
    db: AsyncSession = Depends(get_db_session),
    identity: dict = Depends(require_role("agronomist", "admin")),
):
    feedback = await db.get(Feedback, feedback_id)
    if feedback is None:
        raise HTTPException(status_code=404, detail="Feedback not found")
    if feedback.status != "pending":
        raise HTTPException(status_code=409, detail="Feedback has already been reviewed")
    if payload.status == "approved" and feedback.feedback_type == "incorrect" and not feedback.correct_code:
        raise HTTPException(status_code=422, detail="Approved incorrect feedback must include a verified correct_code")

    feedback.status = payload.status
    feedback.reviewed_by = identity["subject"]
    feedback.reviewed_at = datetime.now(timezone.utc)
    feedback.review_comments = payload.comments.strip()
    await _audit(db, identity, f"feedback_{payload.status}", feedback)
    await db.commit()
    await db.refresh(feedback)
    return feedback
