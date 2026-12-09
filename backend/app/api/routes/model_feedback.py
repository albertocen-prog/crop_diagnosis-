from fastapi import APIRouter, Depends, HTTPException

from app.auth.dependencies import require_role

router = APIRouter(prefix="/feedback-training", tags=["model-feedback"])


@router.post("/candidate")
async def register_candidate(
    feedback_ids: list[str],
    identity: dict = Depends(require_role("agronomist", "admin")),
):
    if not feedback_ids:
        raise HTTPException(status_code=400, detail="At least one feedback record is required")

    return {
        "status": "awaiting-curation",
        "feedback_count": len(feedback_ids),
        "feedback_ids": feedback_ids,
        "submitted_by": identity["subject"],
        "rule": "No retraining until data provenance, de-identification, and expert approval are complete",
    }
