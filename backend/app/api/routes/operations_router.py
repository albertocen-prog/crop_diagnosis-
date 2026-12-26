from fastapi import APIRouter

from app.api.routes import feedback_training, health, metrics, sync

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(sync.router)
api_router.include_router(metrics.router)
api_router.include_router(feedback_training.router)
