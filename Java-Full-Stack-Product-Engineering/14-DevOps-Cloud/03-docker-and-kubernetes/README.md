# Docker, Docker Compose & Kubernetes

![Docker Compose Full-Stack Network](../../assets/devops/docker-compose-fullstack.svg)

![Kubernetes Deployment Flow](../../assets/devops/kubernetes-deployment-flow.svg)

## Production Multi-Stage Dockerfile (Spring Boot 21, Non-Root!)
```dockerfile
FROM eclipse-temurin:21-jdk-alpine AS build
WORKDIR /app
COPY pom.xml .
COPY .mvn .mvn
COPY mvnw .
RUN ./mvnw -q dependency:go-offline
COPY src src
RUN ./mvnw -q package -DskipTests

FROM eclipse-temurin:21-jre-alpine
RUN addgroup -S app && adduser -S app -G app
USER app
WORKDIR /app
COPY --from=build /app/target/*.jar app.jar
EXPOSE 8080
ENTRYPOINT ["java", "-XX:+UseContainerSupport", "-XX:MaxRAMPercentage=70.0", "-jar", "app.jar"]
```
- **Layer caching:** Copy `pom.xml` and resolve deps *before* `COPY src src` so code edits skip re-downloading dependencies!
- **Kubernetes core objects:** `Pod` (ephemeral unit) → `Deployment` (rolling updates, replica count) → `Service` (stable DNS + LB) → `Ingress` (TLS + path routing) → `ConfigMap` / `Secret` → `HPA` (autoscaling CPU/custom metrics).
- **Zero-downtime rollout:** Set `readinessProbe`, `preStop` sleep (5–10s for endpoint drain), `terminationGracePeriodSeconds: 30`, and `server.shutdown: graceful`.
