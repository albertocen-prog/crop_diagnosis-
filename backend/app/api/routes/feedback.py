from fastapi import APIRouter

from app.schemas.feedback import ExpertFeedbackCreate

router = APIRouter(prefix="/feedback", tags="expert-review")

@router.post("")
async def submit_feedback(payload: ExpertFeedbackCreate):
    return {"status": "received", "feedback": payload.model_dump()}
