from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


# -----------------------------
# CREATE INCIDENT TESTS
# -----------------------------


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


# -----------------------------
# LIST INCIDENTS TESTS
# -----------------------------


def test_list_incidents_successfully():
    response = client.get("/api/v1/incidents/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_list_incidents_with_pagination():
    response = client.get("/api/v1/incidents/?skip=0&limit=5")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) <= 5


def test_list_incidents_with_invalid_skip():
    response = client.get("/api/v1/incidents/?skip=-1")

    assert response.status_code == 422


def test_list_incidents_with_invalid_limit():
    response = client.get("/api/v1/incidents/?limit=0")

    assert response.status_code == 422


def test_list_incidents_with_limit_exceeding_maximum():
    response = client.get("/api/v1/incidents/?limit=101")

    assert response.status_code == 422


# -----------------------------
# GET INCIDENT BY ID TESTS
# -----------------------------


def test_get_incident_successfully():
    payload = {
        "title": "Database connection failure",
        "description": "Database connections are failing.",
        "service_name": "database-service",
        "severity": "high",
    }

    create_response = client.post(
        "/api/v1/incidents/",
        json=payload,
    )

    assert create_response.status_code == 201

    incident_id = create_response.json()["id"]

    response = client.get(f"/api/v1/incidents/{incident_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == incident_id
    assert data["title"] == payload["title"]
    assert data["description"] == payload["description"]
    assert data["service_name"] == payload["service_name"]
    assert data["severity"] == payload["severity"]


def test_get_nonexistent_incident():
    response = client.get("/api/v1/incidents/999999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Incident not found"


def test_get_incident_with_invalid_id():
    response = client.get("/api/v1/incidents/invalid")

    assert response.status_code == 422

def test_update_incident_successfully():
    payload = {
        "title": "Payment service unavailable",
        "description": "Payment API is returning HTTP 503 errors.",
        "service_name": "payment-service",
        "severity": "critical",
    }

    create_response = client.post(
        "/api/v1/incidents/",
        json=payload,
    )

    assert create_response.status_code == 201

    incident_id = create_response.json()["id"]

    update_payload = {
        "severity": "low",
        "status": "investigating",
    }

    response = client.patch(
        f"/api/v1/incidents/{incident_id}",
        json=update_payload,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == incident_id
    assert data["severity"] == "low"
    assert data["status"] == "investigating"
    assert data["title"] == payload["title"]
    
def test_update_incident_partial_update():
    payload = {
        "title": "Database connection failure",
        "description": "Database connections are failing.",
        "service_name": "database-service",
        "severity": "high",
    }

    create_response = client.post(
        "/api/v1/incidents/",
        json=payload,
    )

    assert create_response.status_code == 201

    incident_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/incidents/{incident_id}",
        json={"severity": "medium"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["severity"] == "medium"
    assert data["title"] == payload["title"]

def test_update_nonexistent_incident():
    update_payload = {
        "severity": "low",
    }

    response = client.patch(
        "/api/v1/incidents/999999999",
        json=update_payload,
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Incident not found"

def test_update_incident_with_empty_payload():
    payload = {
        "title": "Database connection failure",
        "description": "Database connections are failing.",
        "service_name": "database-service",
        "severity": "high",
    }

    create_response = client.post(
        "/api/v1/incidents/",
        json=payload,
    )

    assert create_response.status_code == 201

    incident_id = create_response.json()["id"]

    response = client.patch(
        f"/api/v1/incidents/{incident_id}",
        json={},
    )

    assert response.status_code == 422