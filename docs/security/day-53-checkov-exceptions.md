# Day 53 - Checkov Security Exceptions

## CKV_K8S_21 - Default namespace
Status: Temporary accepted exception.

Reason:
Existing ServiceMonitor and NetworkPolicy depend on the current namespace arrangement.

Remediation:
Migrate the API, Service, ServiceAccount, NetworkPolicy and monitoring configuration together into a dedicated namespace.

## CKV_K8S_40 - High UID
Status: Temporary accepted exception.

Reason:
The container runs as non-root UID 1000 (appuser). Dockerfile ownership and Kubernetes security context match.

Remediation:
Evaluate a higher UID, update Dockerfile ownership and Kubernetes security context, rebuild and test the image.

## Existing Security Controls
- Non-root execution
- Read-only root filesystem
- Privilege escalation disabled
- All capabilities dropped
- RuntimeDefault seccomp
- ServiceAccount token automount disabled
- SHA-256 image digest pinning
- Resource requests and limits
- Kubernetes NetworkPolicy
