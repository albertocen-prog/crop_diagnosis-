from fastapi import APIRouter

router = APIRouter(prefix="/treatments", tags=["treatments"])

@router.get("/{diagnosis_code}")
async def get_treatments(diagnosis_code: str):
    return {
        "diagnosis_code": diagnosis_code,
        "status": "expert_verification_required",
        "treatments": [],
        "notice": "No recommendation is released until it is vetting-approved.",
    }
