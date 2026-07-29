from fastapi.testclient import TestClient
from app.main import app

# Create a test client using FastAPI's built-in TestClient
client = TestClient(app)


def test_health_check():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "OACA Internal API",
        "version": "1.0.0"
    }


def test_get_flights():
    response = client.get("/api/flights")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3
    assert "flight_id" in data[0]
    assert data[0]["flight_id"] == "TU716"


def test_get_staff():
    response = client.get("/api/staff")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 3
    assert "staff_id" in data[0]
    assert data[0]["email"].endswith("@oaca.nat.tn")
