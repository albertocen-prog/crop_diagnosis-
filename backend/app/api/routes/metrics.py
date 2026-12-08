from fastapi import APIRouter

router = APIRouter(prefix="/metrics", tags=["observability"])

@router.get("/inference")
async def inference_metrics():
    return {
        "prediction_count": 0,
        "unknown_out_of_distribution_count": 0,
        "expert_override_count": 0,
        "model_drift_alert": False,
        "notice": "Replace with a metrics backend such as Prometheus/OpenTelemetry.",
    }
