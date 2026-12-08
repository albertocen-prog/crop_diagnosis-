from fastapi import APIRouter

router = APIRouter(prefix="/api-health", tags=["system"])

@router.get("/live")
async def liveness():
    return {"status": "live"}

@router.get("/ready")
async def readiness():
    return {"status": "ready", "database": "check-required", "object_storage": "check-required"}
