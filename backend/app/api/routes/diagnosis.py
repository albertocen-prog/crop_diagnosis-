from fastapi import APIRouter

from app.schemas.diagnosis import DiagnosisRequest, DiagnosisResponse
from app.diagnosis.service import diagnose_crop

router = APIRouter(prefix="/diagnosis", tags=["diagnosis"])

@router.post("", response_model=DiagnosisResponse)
async def diagnose(payload: DiagnosisRequest):
    return await diagnose_crop(payload)
