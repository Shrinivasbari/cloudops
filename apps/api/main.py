from fastapi import FastAPI, Response, Depends, HTTPException
from pydantic import BaseModel, Field
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
from sqlalchemy.orm import Session
import os
import psutil
import httpx

from apps.api.database import SessionLocal
from apps.api.models import Incident
from apps.api.schemas import (
    IncidentCreate,
    IncidentResponse,
    IncidentStatusUpdate
)
from apps.ai.anomaly_detector import detector


app = FastAPI(
    title="AI-Powered CloudOps",
    description="CloudOps monitoring and incident simulation API",
    version="1.0.0"
)

REQUEST_COUNT = Counter(
    "cloudops_requests_total",
    "Total number of application requests"
)

PROMETHEUS_URL = os.getenv(
    "PROMETHEUS_URL",
    "http://monitoring-kube-prometheus-prometheus.monitoring.svc.cluster.local:9090"
)


class MetricsInput(BaseModel):
    cpu: float = Field(ge=0, le=100)
    memory: float = Field(ge=0, le=100)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def process_ai_detection(cpu, memory, db):
    result = detector.predict([[cpu, memory]])[0]

    incident_id = None
    incident_created = False

    if result == "anomaly":
        existing_incident = db.query(Incident).filter(
            Incident.title == "AI Detected System Anomaly",
            Incident.status.in_(["open", "investigating"])
        ).order_by(Incident.id.desc()).first()

        if existing_incident:
            incident_id = existing_incident.id
        else:
            new_incident = Incident(
                title="AI Detected System Anomaly",
                description=f"CPU: {cpu}%, Memory: {memory}%",
                severity="high",
                status="open"
            )

            db.add(new_incident)
            db.commit()
            db.refresh(new_incident)

            incident_id = new_incident.id
            incident_created = True

    return {
        "cpu": cpu,
        "memory": memory,
        "prediction": result,
        "incident_id": incident_id,
        "incident_created": incident_created
    }


def get_prometheus_metric(query):
    try:
        response = httpx.get(
            f"{PROMETHEUS_URL}/api/v1/query",
            params={"query": query},
            timeout=10.0
        )
        response.raise_for_status()

        data = response.json()

        if data.get("status") != "success":
            raise HTTPException(
                status_code=502,
                detail="Prometheus query failed"
            )

        results = data["data"]["result"]

        if not results:
            raise HTTPException(
                status_code=503,
                detail="Prometheus returned no metric data"
            )

        return float(results[0]["value"][1])

    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Prometheus connection failed: {str(exc)}"
        )


@app.get("/")
def home():
    REQUEST_COUNT.inc()
    return {
        "project": "AI-Powered CloudOps",
        "status": "running",
        "message": "Welcome to CloudOps"
    }


@app.get("/health")
def health():
    REQUEST_COUNT.inc()
    return {"status": "healthy"}


@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )


@app.get("/incidents", response_model=list[IncidentResponse])
def get_incidents(db: Session = Depends(get_db)):
    REQUEST_COUNT.inc()
    return db.query(Incident).order_by(Incident.id.desc()).all()


@app.post(
    "/incidents",
    response_model=IncidentResponse,
    status_code=201
)
def create_incident(
    incident: IncidentCreate,
    db: Session = Depends(get_db)
):
    REQUEST_COUNT.inc()
    new_incident = Incident(**incident.model_dump())
    db.add(new_incident)
    db.commit()
    db.refresh(new_incident)
    return new_incident


@app.get(
    "/incidents/{incident_id}",
    response_model=IncidentResponse
)
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    incident = db.query(Incident).filter(
        Incident.id == incident_id
    ).first()

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@app.patch(
    "/incidents/{incident_id}/status",
    response_model=IncidentResponse
)
def update_incident_status(
    incident_id: int,
    update: IncidentStatusUpdate,
    db: Session = Depends(get_db)
):
    incident = db.query(Incident).filter(
        Incident.id == incident_id
    ).first()

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    incident.status = update.status
    db.commit()
    db.refresh(incident)
    return incident


@app.delete("/incidents/{incident_id}")
def delete_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    incident = db.query(Incident).filter(
        Incident.id == incident_id
    ).first()

    if incident is None:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    db.delete(incident)
    db.commit()
    return {"message": "Incident deleted successfully"}


@app.post("/ai/detect")
def detect_anomaly(
    metrics: MetricsInput,
    db: Session = Depends(get_db)
):
    return process_ai_detection(
        metrics.cpu,
        metrics.memory,
        db
    )


@app.get("/ai/detect/live")
def detect_live_anomaly(db: Session = Depends(get_db)):
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent

    result = process_ai_detection(cpu, memory, db)
    result["source"] = "live_system_metrics"

    return result


@app.get("/ai/detect/prometheus")
def detect_prometheus_anomaly(
    db: Session = Depends(get_db)
):
    cpu_query = (
        '100 * (1 - avg(rate('
        'node_cpu_seconds_total{mode="idle"}[2m])))'
    )

    memory_query = (
        '100 * (1 - '
        'node_memory_MemAvailable_bytes / '
        'node_memory_MemTotal_bytes)'
    )

    cpu = get_prometheus_metric(cpu_query)
    memory = get_prometheus_metric(memory_query)

    result = process_ai_detection(cpu, memory, db)
    result["source"] = "prometheus_node_exporter"

    return result


@app.get("/fail")
def fail():
    REQUEST_COUNT.inc()
    return Response(
        content='{"error": "Simulated application failure"}',
        status_code=500,
        media_type="application/json"
    )


@app.get("/crash")
def crash():
    os._exit(1)
