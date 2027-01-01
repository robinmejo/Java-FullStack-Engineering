# DevOps and Cloud Engineering

## Learning Objectives

- Work with Linux, Git, Maven/Gradle, Docker, Kubernetes, CI/CD, and AWS fundamentals.
- Build deployable Spring Boot and Angular applications.
- Add health, logs, metrics, alerts, and rollback.

## Docker

Use a build stage and runtime stage when appropriate:

```dockerfile
FROM eclipse-temurin:21-jre
WORKDIR /app
COPY target/app.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

Run as a non-root user, avoid secrets in layers, and use a `.dockerignore`.

## CI/CD

A pipeline should build, test, scan, package, publish, deploy to a non-production environment, verify, and promote. Production deployment should have rollback and health verification.

## Kubernetes

| Resource | Purpose |
|---|---|
| Pod | One or more containers sharing network |
| Deployment | Desired replicas and rolling update |
| Service | Stable in-cluster discovery |
| ConfigMap | Non-secret configuration |
| Secret | Sensitive configuration with platform controls |
| Ingress | External HTTP routing |

Configure liveness and readiness separately. Liveness detects restart need; readiness prevents traffic to an unready instance.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: employee-api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: employee-api
  template:
    metadata:
      labels:
        app: employee-api
    spec:
      containers:
        - name: api
          image: example/employee-api:1.0.0
          ports:
            - containerPort: 8080
          readinessProbe:
            httpGet:
              path: /actuator/health/readiness
              port: 8080
          resources:
            requests:
              cpu: 250m
              memory: 512Mi
            limits:
              memory: 1Gi
```

Readiness failure removes the pod from service endpoints; it should not restart a process merely because a downstream dependency is briefly unavailable. Configure probes and actuator exposure according to the security policy.

## AWS Basics

- EC2: virtual servers.
- S3: object storage.
- RDS: managed relational databases.
- IAM: identities and authorization.
- VPC: isolated networking.
- Load balancer: traffic distribution.
- CloudWatch: logs, metrics, alarms.

IAM policies should use least privilege and explicit resource boundaries.

## Deployment Checklist

- Database migration plan
- Backward-compatible API
- Health checks
- Rollback plan
- Resource limits
- Secrets rotation
- Metrics and alerts
- Correlation IDs
