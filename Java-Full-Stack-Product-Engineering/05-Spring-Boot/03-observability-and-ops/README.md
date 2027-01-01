# Observability & Operations: Actuator, Health Checks, Logging & Metrics

## 1. Actuator Probes (Kubernetes Liveness vs. Readiness)
Expose **only safe endpoints** on an internal management port — never expose `/actuator/env`, `/heapdump`, or `/beans` to the public internet!

```yaml
management:
  server:
    port: 8081                      # separate internal port
  endpoints:
    web:
      exposure:
        include: health,info,prometheus
  endpoint:
    health:
      probes:
        enabled: true               # /actuator/health/liveness & /readiness
```
- **Liveness probe:** Is the JVM alive? (Failing restarts the pod — do **NOT** check PostgreSQL here or a DB hiccup causes a restart storm!)
- **Readiness probe:** Can this pod accept traffic? (Check DB / essential dependency; failing removes pod from Load Balancer temporarily!)

## 2. Structured Logging & MDC Correlation ID
- Log **JSON in production** (Logback + Logstash encoder) with `timestamp`, `level`, `service`, `traceId`/`correlationId`, `message`.
- **MDC pitfall:** Always clear `MDC.clear()` in a `finally` block inside your `OncePerRequestFilter`, or pooled Tomcat threads leak the previous user's `traceId` / `tenantId`!
- **Security:** Never log passwords, JWTs, API keys, card numbers, or raw PII.

## 3. Metrics (Micrometer → Prometheus → Grafana)
Track the **4 Golden Signals** (or **RED**: Rate, Errors, Duration):
- Request rate (RPS), error rate (`5xx` %), latency **percentiles** (`p50`, `p95`, `p99` — never just averages!), and saturation (HikariCP active/pending connections, JVM heap/GC pause, CPU).
- **Cardinality trap:** Never put `userId`, `orderId`, or raw URL paths with IDs as metric tags! Use templated route `/api/v1/employees/{id}`.
