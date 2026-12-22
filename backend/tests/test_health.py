from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)

def test_health_check_status_code():
    response = client.get("/api/v1/health")

    assert response.status_code == 200

def test_health_check_response():
    response = client.get("/api/v1/health")

    assert response.json() == {
        "status": "healthy",
        "service": "CyberRadar API",
        "version": "0.1.0"
    }
