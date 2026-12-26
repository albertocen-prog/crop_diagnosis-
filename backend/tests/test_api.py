import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_treatment_endpoint_requires_vetting():
    response = client.get("/api/v1/treatments/example")
    assert response.status_code == 200
    assert response.json()["status"] == "expert_verification_required"


def test_feedback_schema_accepts_supported_values():
    from app.schemas.feedback import ExpertFeedbackCreate

    payload = ExpertFeedbackCreate(
        diagnosis_id="9b2cb4a7-f4d7-4d51-9069-f0ce77a1c07d",
        feedback_type="incorrect",
        correct_code="RUST_001",
        comments="The lesion pattern is not consistent.",
    )
    assert payload.correct_code == "RUST_001"
