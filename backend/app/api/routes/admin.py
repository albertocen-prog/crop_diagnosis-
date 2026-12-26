from fastapi import APIRouter, Depends

from app.auth.dependencies import require_role

router = APIRouter(prefix="/admin", tags=["administration"])


@router.get("/health")
async def admin_health(identity: dict = Depends(require_role("admin", "auditor"))):
    return {"status": "authorized", "subject": identity["subject"]}
