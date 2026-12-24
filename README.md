# CloudOps — Cloud-Native DevOps, Security & Monitoring Platform

A cloud-native DevOps platform designed to automate application deployment, improve infrastructure reliability, and provide application observability through containerization, Kubernetes orchestration, CI/CD automation, security scanning, monitoring, and centralized logging.

The project demonstrates an end-to-end DevOps workflow using a containerized FastAPI application deployed on Kubernetes, with automated builds, security checks, monitoring, and alerting.

---

## Architecture

```text
                     DEVELOPER
                         |
                         v
                  GITHUB REPOSITORY
                         |
                         v
                  GITHUB ACTIONS
                         |
             +-----------+-----------+
             |                       |
             v                       v
        BUILD & TEST             SECURITY SCAN
             |                       |
             +-----------+-----------+
                         |
                         v
                   DOCKER IMAGE
                         |
                         v
                GITHUB CONTAINER
                    REGISTRY
                         |
                         v
                SELF-HOSTED RUNNER
                         |
                         v
                 KIND KUBERNETES
                         |
                         v
                 CLOUDOPS SERVICE
                         |
              +----------+----------+
              |                     |
              v                     v
         API REPLICA 1         API REPLICA 2
              |                     |
              +----------+----------+
                         |
              +----------+----------+
              |                     |
              v                     v
          POSTGRESQL            /METRICS
                                    |
                                    v
                                PROMETHEUS
                                    |
                                    v
                                 GRAFANA

 Kubernetes Pod Logs
         |
         v
    GRAFANA ALLOY
         |
         v
        LOKI
         |
         v
    GRAFANA EXPLORE

 Prometheus Alerts
         |
         v
    ALERTMANAGER
         |
         v
       SLACK
```

---

## Project Objectives

- Automate application build, testing, and deployment.
- Containerize applications using Docker.
- Orchestrate application containers using Kubernetes.
- Implement CI/CD automation using GitHub Actions.
- Scan container images for security vulnerabilities.
- Monitor application and infrastructure metrics.
- Centralize Kubernetes application logs.
- Configure automated monitoring alerts.
- Establish a foundation for future AI-assisted operations.

---

## Technology Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Database Driver | Psycopg 3 |
| Containerization | Docker |
| Orchestration | Kubernetes, Kind |
| CI/CD | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Security Scanning | Trivy |
| Monitoring | Prometheus, Grafana |
| Logging | Loki, Grafana Alloy |
| Alerting | Prometheus Alertmanager, Slack |
| Infrastructure Metrics | Kubernetes Metrics Server |
| Version Control | Git, GitHub |

---

## Application Features

The CloudOps API is developed using Python and FastAPI.

### API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information |
| `/health` | Application health check |
| `/metrics` | Prometheus application metrics |
| `/docs` | Interactive API documentation |
| `/fail` | HTTP error simulation |
| `/crash` | Application crash simulation |

### Monitoring Metrics

Application monitoring includes:

- Total API requests.
- API request rate.
- Application availability.

Infrastructure monitoring includes:

- Kubernetes pod restarts.
- Container CPU utilization.
- Container memory utilization.

---

## Kubernetes Deployment

The application is deployed on a local Kubernetes cluster created using Kind.

### Deployment Configuration

| Configuration | Value |
|---|---|
| Cluster | `cloudops-cluster` |
| Deployment | `cloudops-api` |
| Service | `cloudops-service` |
| Desired replicas | 2 |
| Container registry | GHCR |
| Container runtime | Docker |

### Verify Kubernetes Deployment

```powershell
kubectl get nodes
kubectl get pods -o wide
kubectl get deployments
kubectl get services
```

### Access the Application

Start port forwarding:

```powershell
kubectl port-forward service/cloudops-service 8000:8000
```

Application URLs:

- API: http://127.0.0.1:8000/
- Health: http://127.0.0.1:8000/health
- API Documentation: http://127.0.0.1:8000/docs
- Metrics: http://127.0.0.1:8000/metrics

---

## CI/CD Pipeline

GitHub Actions automates the continuous integration and deployment process.

### Pipeline Workflow

1. Developer pushes code to the GitHub repository.
2. GitHub Actions triggers the CI/CD workflow.
3. Python dependencies are installed.
4. Automated tests are executed.
5. Docker image is built.
6. Trivy scans the container image.
7. Docker image is published to GHCR.
8. Self-hosted Windows runner retrieves the image.
9. Image is loaded into the Kind Kubernetes cluster.
10. Kubernetes deployment is updated.
11. Deployment rollout is verified.
12. Application health is checked.

### Pipeline Configuration

| Component | Configuration |
|---|---|
| Workflow file | `.github/workflows/ci.yml` |
| Build runner | GitHub-hosted Ubuntu |
| Deployment runner | Self-hosted Windows |
| Image registry | `ghcr.io/shrinivasbari/cloudops-api` |
| Kubernetes cluster | `cloudops-cluster` |

### Latest CI/CD Verification

The GitHub Actions workflow completed successfully for commit `57a9eb5`.

| Pipeline Job | Result |
|---|---|
| Security scan | Passed |
| Build and test | Passed |
| Deploy to Kind | Passed |

Deployment verification:

- Latest container image successfully deployed.
- Kubernetes rollout completed successfully.
- Two API replicas running and ready.
- No container restarts reported during final verification.
- Psycopg binary driver verified successfully.
- API health endpoint returned HTTP 200.

---

## Security

Security checks are integrated into the CI/CD workflow.

Implemented security practices:

- Automated container image scanning using Trivy.
- Vulnerability checks during CI/CD.
- Container image publishing through GHCR.
- Version-controlled application and infrastructure configuration.
- Automated security scan in GitHub Actions.

---

## Monitoring and Observability

Prometheus and Grafana provide application and infrastructure observability.

### Monitoring Components

**Prometheus**
- Collects application metrics.
- Scrapes configured monitoring targets.
- Provides metrics for monitoring and alert evaluation.

**Grafana**
- Visualizes monitoring metrics.
- Provides dashboards for application and Kubernetes monitoring.
- Supports log exploration through Loki.

**ServiceMonitor**
- Configures Prometheus scraping for the CloudOps service.

### Dashboard Panels

1. CloudOps Total Requests
2. CloudOps Request Rate
3. CloudOps API Availability
4. CloudOps Pod Restarts
5. CloudOps API CPU Usage
6. CloudOps API Memory Usage

### Example Prometheus Queries

Total requests:

```promql
cloudops_requests_total
```

Request rate:

```promql
sum(rate(cloudops_requests_total[1m]))
```

Service availability:

```promql
up{namespace="default",service="cloudops-service"}
```

---

## Centralized Logging

The project uses Grafana Alloy and Loki for Kubernetes log collection and exploration.

Logging workflow:

```text
Kubernetes Pods
      |
      v
  Grafana Alloy
      |
      v
     Loki
      |
      v
 Grafana Explore
```

- Grafana Alloy collects Kubernetes pod logs.
- Loki stores and indexes log metadata.
- Grafana Explore provides a central interface for log queries.

---

## Alerting

Prometheus Alertmanager handles monitoring alerts.

Alert workflow:

```text
Prometheus
    |
    v
PrometheusRule
    |
    v
Alertmanager
    |
    v
   Slack
```

Components:

- PrometheusRule defines alert conditions.
- Alertmanager processes and routes alerts.
- Slack integration delivers notifications.

---

## Project Structure

```text
cloudops/
|
|-- .github/
|   |-- workflows/
|       |-- ci.yml
|
|-- apps/
|   |-- api/
|       |-- main.py
|       |-- Dockerfile
|
|-- infra/
|   |-- k8s/
|       |-- deployment.yaml
|       |-- service.yaml
|       |-- cloudops-servicemonitor.yaml
|       |-- cloudops-alerts.yaml
|       |-- alertmanager-slack.yaml
|
|-- backend/
|-- frontend/
|-- docs/
|
|-- requirements.txt
|-- README.md
|-- .gitignore
```

---

## Future Enhancements

The following features are planned for future development:

### Cloud Infrastructure
- AWS cloud deployment.
- Terraform-based infrastructure provisioning.
- Cloud resource management.

### AI and Machine Learning
- ML-based infrastructure anomaly detection.
- Deep learning-based resource usage prediction.
- AI-assisted incident analysis.
- Automated incident recommendations.

### Application Development
- React-based CloudOps management dashboard.
- Expanded incident management functionality.
- Authentication and role-based access control.

---

## Project Status

**Current status: Core CloudOps implementation completed.**

The project currently includes:

- Containerized FastAPI application.
- Kubernetes deployment with two replicas.
- Automated GitHub Actions CI/CD pipeline.
- GHCR container image publishing.
- Trivy security scanning.
- Prometheus and Grafana monitoring.
- Centralized logging with Loki and Grafana Alloy.
- Alertmanager and Slack integration.
- PostgreSQL connectivity configuration.

The latest deployment completed successfully, and the API health endpoint returned HTTP 200.

**Note:** AI, Machine Learning, and Deep Learning functionality is planned for a future AIOps phase and is not part of the current implementation.

---

## Repository

**GitHub:** https://github.com/Shrinivasbari/cloudops

**Branch:** `main`

---

## Author

**Shrinivas Bari**

GitHub: https://github.com/Shrinivasbari
