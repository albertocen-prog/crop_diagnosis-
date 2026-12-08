from fastapi import APIRouter

from app.api.routes import admin, diagnosis, feedback, health, images, treatments, vetting

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(admin.router)
api_router.include_router(images.router)
api_router.include_router(diagnosis.router)
api_router.include_router(feedback.router)
api_router.include_router(treatments.router)
api_router.include_router(vetting.router)
