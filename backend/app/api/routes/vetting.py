from fastapi import APIRouter, Depends

from app.auth.dependencies import require_role

router = APIRouter(prefix="/vetting", tags=["expert-vetting"])


@router.post("/submit/{record_id}")
async def submit_for_review(record_id: str, identity: dict = Depends(require_role("agronomist", "admin"))):
    return {"record_id": record_id, "status": "pending-first-review", "submitted_by": identity["subject"]}


@router.post("/{record_id}/approve")
async def approve_record(record_id: str, identity: dict = Depends(require_role("agronomist", "admin"))):
    return {"record_id": record_id, "status": "approved-pending-second-review", "reviewer": identity["subject"]}


@router.post("/{record_id}/release")
async def release_record(record_id: str, identity: dict = Depends(require_role("admin"))):
    return {"record_id": record_id, "status": "released", "released_by": identity["subject"]}
