from fastapi import APIRouter

from app.api.routes import diagnosis, feedback, health, images, treatments

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(images.router)
api_router.include_router(diagnosis.router)
api_router.include_router(feedback.router)
api_router.include_router(treatments.router)
