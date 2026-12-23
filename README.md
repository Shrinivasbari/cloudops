# AI-Powered CloudOps





\## Monitoring and Observability



The CloudOps application uses Prometheus and Grafana for monitoring.



\### Monitoring Components

\- Prometheus: Collects application and Kubernetes metrics.

\- Grafana: Visualizes monitoring metrics.

\- ServiceMonitor: Configures Prometheus scraping.

\- Kubernetes: Runs two CloudOps API replicas.



\### Application Metrics

\- Total API requests

\- API request rate

\- API availability

\- Pod restarts

\- CPU usage

\- Memory usage



\### Verification

\- Both API replicas are Running and Ready.

\- Prometheus successfully scrapes both API replicas.

\- Both Prometheus targets report UP.

\- Grafana dashboard displays all six monitoring panels.

