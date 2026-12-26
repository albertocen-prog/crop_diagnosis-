from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_admin_endpoint_requires_authentication():
    response = client.get("/api/v1/admin/health")
    assert response.status_code == 401


def test_vetting_route_requires_authentication():
    response = client.post("/api/v1/vetting/submit/example")
    assert response.status_code == 401
