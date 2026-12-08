from fastapi import APIRouter, Depends

from app.auth.dependencies import get_current_identity

router = APIRouter(prefix="/sync", tags=["offline-sync"])

@router.post("/queue")
async def queue_diagnosis(identity: dict = Depends(get_current_identity)):
    return {
        "status": "accepted",
        "subject": identity["subject"],
        "conflict_policy": "server-record-wins-after-expert-review",
    }

@router.get("/approved-content")
async def approved_content(identity: dict = Depends(get_current_identity)):
    return {
        "status": "ok",
        "expires_in_seconds": 3600,
        "treatments": [],
        "notice": "Only expert-approved records are returned.",
    }
