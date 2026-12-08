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
