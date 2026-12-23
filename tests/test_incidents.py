import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from apps.api.main import app, get_db
from apps.api.database import Base
from apps.api.models import Incident

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(bind=engine)


def override_get_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_create_incident():
    response = client.post(
        "/incidents",
        json={
            "title": "Test CPU alert",
            "description": "CPU exceeded 90%",
            "severity": "high"
        }
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Test CPU alert"


def test_get_incidents():
    response = client.get("/incidents")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_update_incident_status():
    response = client.post(
        "/incidents",
        json={"title": "Test status update"}
    )
    incident_id = response.json()["id"]

    response = client.patch(
        f"/incidents/{incident_id}/status",
        json={"status": "resolved"}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "resolved"


def test_invalid_status():
    response = client.patch(
        "/incidents/1/status",
        json={"status": "unknown"}
    )
    assert response.status_code == 422
def test_get_incident_by_id():
    created = client.post(
        "/incidents",
        json={"title": "API lookup test"}
    )
    incident_id = created.json()["id"]

    response = client.get(f"/incidents/{incident_id}")

    assert response.status_code == 200
    assert response.json()["title"] == "API lookup test"

    missing = client.get("/incidents/99999")
    assert missing.status_code == 404
def test_delete_incident():
    created = client.post(
        "/incidents",
        json={"title": "Incident deletion test"}
    )
    incident_id = created.json()["id"]

    response = client.delete(f"/incidents/{incident_id}")
    assert response.status_code == 200

    missing = client.get(f"/incidents/{incident_id}")
    assert missing.status_code == 404


def test_delete_missing_incident():
    response = client.delete("/incidents/99999")
    assert response.status_code == 404

def test_invalid_incident_severity():
    response = client.post(
        "/incidents",
        json={
            "title": "Invalid severity test",
            "severity": "critical"
        }
    )

    assert response.status_code == 422
