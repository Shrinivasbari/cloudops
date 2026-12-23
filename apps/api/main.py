from fastapi import FastAPI, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST
import os

app = FastAPI(
    title="AI-Powered CloudOps",
    description="CloudOps monitoring and incident simulation API",
    version="1.0.0"
)

REQUEST_COUNT = Counter(
    "cloudops_requests_total",
    "Total number of application requests"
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
