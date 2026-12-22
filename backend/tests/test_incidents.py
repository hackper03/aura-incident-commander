from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_create_incident_successfully():
    payload = {
        "title": "Payment service unavailable",
        "description": "Payment API is returning HTTP 503 errors.",
        "service_name": "payment-service",
        "severity": "critical",
    }

    response = client.post("/api/v1/incidents/", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["id"] is not None
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["service_name"] == payload["service_name"]
    assert data["severity"] == payload["severity"]
    assert data["status"] == "open"
    assert data["created_at"] is not None


def test_create_incident_with_invalid_severity():
    payload = {
        "title": "Payment service unavailable",
        "description": "Payment API is returning HTTP 503 errors.",
        "service_name": "payment-service",
        "severity": "urgent",
    }

    response = client.post("/api/v1/incidents/", json=payload)

    assert response.status_code == 422


def test_create_incident_with_missing_fields():
    payload = {
        "title": "Payment service unavailable",
    }

    response = client.post("/api/v1/incidents/", json=payload)

    assert response.status_code == 422


def test_create_incident_with_short_title():
    payload = {
        "title": "Bad",
        "description": "Payment API is returning HTTP 503 errors.",
        "service_name": "payment-service",
        "severity": "critical",
    }

    response = client.post("/api/v1/incidents/", json=payload)

    assert response.status_code == 422
