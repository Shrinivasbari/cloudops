# AI-Powered CloudOps

An AI-Powered CloudOps platform focused on automating application deployment, monitoring infrastructure, and improving operational reliability using DevOps and cloud-native technologies.

The platform combines Docker, Kubernetes, GitHub Actions CI/CD, security scanning, monitoring, centralized logging, and alerting.

## Project Objectives

- Automate application build, testing, and deployment.
- Deploy containerized applications using Kubernetes.
- Monitor application and infrastructure health.
- Collect and visualize application metrics.
- Centralize Kubernetes application logs.
- Configure automated monitoring alerts.
- Establish a foundation for AI-assisted incident analysis.

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Containerization | Docker |
| Orchestration | Kubernetes, Kind |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry (GHCR) |
| Monitoring | Prometheus, Grafana |
| Logging | Loki, Grafana Alloy |
| Alerting | Prometheus Alertmanager, Slack |
| Security Scanning | Trivy |
| Infrastructure Metrics | Kubernetes Metrics Server |
| Version Control | Git, GitHub |

## Architecture Overview

```text
                 Developer
                     |
                     v
                  GitHub
                     |
                     v
              GitHub Actions
                     |
          +----------+----------+
          |                     |
          v                     v
      Run Tests             Docker Build
                                |
                                v
                           Trivy Scan
                                |
                                v
                        Push Image to GHCR
                                |
                                v
                       Self-Hosted Runner
                                |
                                v
                       Kind Kubernetes
                                |
                                v
                         CloudOps API
                          /         \
                         v           v
                    API Pod 1    API Pod 2
                         \           /
                          v         v
                          Prometheus
                              |
                              v
                           Grafana

     Kubernetes Logs --> Grafana Alloy --> Loki

     Prometheus Alerts --> Alertmanager --> Slack
```

## Application Features

The CloudOps API is developed using FastAPI.

### API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Returns application information and status |
| `/health` | Checks application health |
| `/metrics` | Exposes Prometheus metrics |
| `/fail` | Simulates an HTTP 500 error |
| `/crash` | Simulates an application process crash |
| `/docs` | Interactive API documentation |

### Application Metrics

Prometheus collects application metrics, including:

- Total API requests
- API request rate
- API availability

Kubernetes monitoring includes:

- Pod restarts
- Container CPU usage
- Container memory usage

## Kubernetes Deployment

The application runs inside a local Kubernetes cluster created using Kind.

### Deployment Details

- **Cluster:** `cloudops-cluster`
- **Deployment:** `cloudops-api`
- **Service:** `cloudops-service`
- **Replicas:** 2
- **Container Registry:** GHCR

### Verify Deployment

```powershell
kubectl get nodes
kubectl get pods -o wide
kubectl get services
kubectl get deployment cloudops-api
```

### Access the API

```powershell
kubectl port-forward service/cloudops-service 8000:8000
```

Open these URLs after port forwarding:

- API: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/health
- API Documentation: http://127.0.0.1:8000/docs
- Metrics: http://127.0.0.1:8000/metrics

## CI/CD Pipeline

GitHub Actions automates continuous integration and deployment.

### Pipeline Workflow

1. Developer pushes code to the `main` branch.
2. GitHub Actions triggers the workflow.
3. Python dependencies are installed.
4. Automated tests execute using Pytest.
5. Docker image is built.
6. Trivy scans the Docker image for vulnerabilities.
7. Docker image is pushed to GitHub Container Registry.
8. A self-hosted Windows runner pulls the published image.
9. The image is loaded into the Kind Kubernetes cluster.
10. Kubernetes deployment is updated.
11. Deployment rollout is verified.
12. API health is checked.

### CI/CD Configuration

- **Workflow:** `.github/workflows/ci.yml`
- **Build runner:** GitHub-hosted Ubuntu runner
- **Deployment runner:** Self-hosted Windows runner
- **Container registry:** `ghcr.io/shrinivasbari/cloudops-api`
- **Kubernetes cluster:** `cloudops-cluster`

### Latest CI/CD Validation

The GitHub Actions workflow completed successfully for commit `57a9eb5`.

| Pipeline Job | Result |
|---|---|
| Security scan | Passed |
| Build and test | Passed |
| Deploy to Kind | Passed |

Additional verification:

- Docker image successfully published to GHCR.
- Kubernetes deployment successfully updated.
- Both API replicas running and ready.
- Deployment rollout successfully completed.
- API health check returned HTTP 200.
- Psycopg binary driver successfully verified.
- Security scan summary reported no leaks detected.

## Monitoring and Observability

The project uses Prometheus and Grafana for monitoring application and Kubernetes metrics.

### Monitoring Components

- **Prometheus:** Collects application and Kubernetes metrics.
- **Grafana:** Visualizes monitoring metrics through dashboards.
- **ServiceMonitor:** Configures Prometheus scraping.
- **Kubernetes:** Runs two CloudOps API replicas.

### Grafana Dashboard Panels

1. CloudOps Total Requests
2. CloudOps Request Rate
3. CloudOps API Availability
4. CloudOps Pod Restarts
5. CloudOps API CPU Usage
6. CloudOps API Memory Usage

### Prometheus Verification

Example Prometheus queries:

```promql
cloudops_requests_total
```

```promql
sum(rate(cloudops_requests_total[1m]))
```

```promql
up{namespace="default",service="cloudops-service"}
```

## Logging and Alerting

### Centralized Logging

- Grafana Alloy collects Kubernetes pod logs.
- Loki stores and provides access to collected logs.
- Grafana Explore is used to query and inspect logs.

### Alerting

- PrometheusRule defines monitoring alerts.
- Alertmanager processes and routes alerts.
- Slack integration delivers alert notifications.

## Project Structure

```text
cloudops/
├── .github/
│   └── workflows/
│       └── ci.yml
├── apps/
│   └── api/
│       ├── main.py
│       └── Dockerfile
├── infra/
│   └── k8s/
│       ├── deployment.yaml
│       ├── service.yaml
│       ├── cloudops-servicemonitor.yaml
│       ├── cloudops-alerts.yaml
│       └── alertmanager-slack.yaml
├── backend/
├── frontend/
├── docs/
├── requirements.txt
├── README.md
└── .gitignore
```

## Future Enhancements

- Terraform-based cloud infrastructure provisioning.
- AWS deployment and cloud resource management.
- Expanded PostgreSQL-backed incident and deployment management.
- User authentication and role-based access control.
- AI-powered incident analysis and root cause detection.
- Automated incident recommendations.
- React-based CloudOps management dashboard.
- Advanced security and infrastructure monitoring.

## Repository

**GitHub:** https://github.com/Shrinivasbari/cloudops

**Branch:** `main`

## Project Status

The project includes:

- Containerized FastAPI application.
- Kubernetes deployment with two replicas.
- Automated GitHub Actions CI/CD pipeline.
- Docker image publishing through GHCR.
- Trivy security scanning.
- Prometheus and Grafana monitoring.
- Centralized logging using Loki and Grafana Alloy.
- Alerting integration using Alertmanager and Slack.
- PostgreSQL connectivity with the Psycopg binary driver.

The latest deployment and API health checks completed successfully.

## Author

**Shrinivas Bari**

GitHub: https://github.com/Shrinivasbari
