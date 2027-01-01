# Resilience & Observability: Circuit Breaker, Retry, Timeout, Bulkhead & Tracing

![Circuit Breaker State Machine](../../assets/microservices/circuit-breaker-state-machine.svg)

![Distributed Tracing Span Waterfall](../../assets/microservices/distributed-tracing-spans.svg)

---

## The 6 Resilience Pillars (Apply in This Order!)
1. **Explicit Timeouts (Mandatory on EVERY network call!):** Connect + read timeout. Without timeouts, one hung dependency freezes every thread in your caller!
2. **Bounded Retries + Exponential Backoff + Jitter:** Only on **transient** failures (`503`, network reset) and **ONLY on idempotent operations** (never blindly retry a non-idempotent `POST /charge`!). Jitter prevents synchronized retry storms!
3. **Circuit Breaker (Resilience4j):** Stops hammering a dying downstream service; fails fast with safe fallback (`CLOSED → OPEN → HALF_OPEN`).
4. **Bulkhead:** Isolate thread/connection pools per downstream dependency so a slow Recommendation API cannot starve Checkout!
5. **Rate Limiting & Load Shedding:** Return `429 Too Many Requests` / `503` gracefully before memory/CPU collapse (always include `Retry-After`).
6. **Load Balancing:** Round-robin, least-connections, or consistent hashing; pair with active health/readiness probes.

## Observability: Three Correlated Pillars
- **Metrics (Prometheus / Grafana):** Detect *when* p95 latency or 5xx rate spikes (low-cardinality labels!).
- **Traces (OpenTelemetry + Tempo/Jaeger):** Propagate W3C `traceparent` across HTTP & Kafka headers to pinpoint *which* downstream hop stalled.
- **Structured Logs (JSON + `traceId`):** Explain *why* that specific request failed.
