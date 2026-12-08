from fastapi import APIRouter

router = APIRouter(prefix="/feedback-training", tags=["model-feedback"])

@router.post("/candidate")
async def register_candidate(feedback_ids: list[str]):
    if not feedback_ids:
        return {"status": "rejected", "reason": "No approved feedback supplied"}
    return {
        "status": "awaiting-curation",
        "feedback_count": len(feedback_ids),
        "rule": "No retraining until data provenance and expert approval are complete",
    }
