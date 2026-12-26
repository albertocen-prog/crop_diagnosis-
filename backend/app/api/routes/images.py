from fastapi import APIRouter, UploadFile, File, HTTPException

from app.images.validation import validate_crop_image

router = APIRouter(prefix="/images", tags=["images"])

@router.post("/validate")
async def validate_image(file: UploadFile = File(...)):
    try:
        return await validate_crop_image(file)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
