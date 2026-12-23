from fastapi.testclient import TestClient
from apps.api.main import app

client = TestClient(app)


def test_normal_metrics():
    response = client.post(
        "/ai/detect",
        json={"cpu": 7, "memory": 23}
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "normal"
    assert response.json()["incident_id"] is None
    assert response.json()["incident_created"] is False


def test_actual_baseline_metrics():
    response = client.post(
        "/ai/detect",
        json={"cpu": 5.6, "memory": 22.8}
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "normal"


def test_anomalous_metrics():
    response = client.post(
        "/ai/detect",
        json={"cpu": 90, "memory": 90}
    )

    assert response.status_code == 200
    assert response.json()["prediction"] == "anomaly"

    incident_id = response.json()["incident_id"]
    assert incident_id is not None

    incident = client.get(f"/incidents/{incident_id}")

    assert incident.status_code == 200
    assert incident.json()["severity"] == "high"
    assert incident.json()["status"] == "open"


def test_repeated_anomaly_does_not_create_duplicate():
    first = client.post(
        "/ai/detect",
        json={"cpu": 90, "memory": 90}
    )

    second = client.post(
        "/ai/detect",
        json={"cpu": 95, "memory": 95}
    )

    assert first.json()["incident_id"] == second.json()["incident_id"]
    assert second.json()["incident_created"] is False


def test_invalid_metrics():
    response = client.post(
        "/ai/detect",
        json={"cpu": 150, "memory": 45}
    )

    assert response.status_code == 422
