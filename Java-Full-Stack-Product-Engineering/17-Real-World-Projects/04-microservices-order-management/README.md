# Project 4 — Microservices Order Management

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
Event-driven **7-service architecture** (`API Gateway`, `User`, `Product`, `Order`, `Inventory`, `Payment`, `Notification`) built with **Spring Boot 3, Apache Kafka (KRaft), Redis 7, PostgreSQL 16 (DB-per-service), OpenTelemetry, and Resilience4j**.

## 2. Business Problem
Scale independent domain teams and isolate failures (e.g., slow Notification/Payment must never take down Product browsing or Order intake!).

## 3. Functional Requirements
- Distributed order workflow orchestrated via **Saga + Transactional Outbox**; idempotent Kafka consumers; Dead Letter Topics; real-time order status query; Redis caching & rate limiting.

## 4. Non-Functional Requirements
- Independent deployments; eventual consistency SLA (<5s order confirmation); zero lost events on broker restart; distributed trace visibility.

## 5. Roles & Permissions
- `USER` (browse/order/track) · `ADMIN` (catalog/ops/DLT replay).

## 6. Architecture Diagram
![Microservices Order Management Architecture](../../assets/projects/p4-microservices-order-arch.svg)

## 7. Component Responsibilities
- **API Gateway:** TLS, JWT verify, rate limit, routing.
- **6 Domain Services:** Each owns a private PostgreSQL DB — zero shared tables!
- **Kafka Backbone:** `orders.events`, `inventory.events`, `payments.events`, + `.dlt` topics.

## 8. Database Schema (PostgreSQL 16)
```sql
-- Inside Order Service DB (same pattern inside Inventory & Payment DBs):
CREATE TABLE orders (
    order_id   UUID PRIMARY KEY,
    user_id    BIGINT NOT NULL,
    status     VARCHAR(30) NOT NULL, -- PENDING, STOCK_RESERVED, PAID, CANCELLED
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE outbox_events (
    event_id       UUID PRIMARY KEY,
    aggregate_type VARCHAR(40) NOT NULL,
    aggregate_id   VARCHAR(80) NOT NULL,
    event_type     VARCHAR(60) NOT NULL,
    payload        JSONB NOT NULL,
    published_at   TIMESTAMPTZ
);
CREATE INDEX idx_outbox_unpub ON outbox_events(created_at) WHERE published_at IS NULL;

CREATE TABLE processed_events (
    event_id     UUID PRIMARY KEY,
    processed_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

## 9. ER Diagram
![Microservices Order Management ER Diagram](../../assets/projects/p4-microservices-order-er.svg)

## 10. API Specification
- Public via Gateway: `POST /api/v1/orders` (`202 Accepted` or `201 PENDING` + `Location`) · `GET /api/v1/orders/{id}` · `GET /api/v1/products`
- Internal async events (JSON Schema / Avro): `OrderCreated`, `StockReserved`, `StockFailed`, `PaymentCharged`, `PaymentFailed`, `OrderCancelled`.

## 11. Authentication & Authorization
Gateway validates JWT via JWKS & forwards trusted signed/internal context headers; services verify scopes independently (defense-in-depth!).

## 12. Backend Implementation (Spring Boot / Java 21)
```java
@Transactional
public void handleStockReserved(OrderEvent event) {
    // Idempotent consumer guard inside SAME DB transaction!
    int inserted = jdbc.update(
        "INSERT INTO processed_events(event_id) VALUES (?) ON CONFLICT DO NOTHING",
        event.eventId());
    if (inserted == 0) return; // duplicate redelivery safely skipped!

    Order order = orderRepo.findById(event.orderId()).orElseThrow();
    order.markStockReserved();
    outboxRepo.save(OutboxEvent.of("ORDER", order.getId(), "ChargePaymentRequested", order));
}
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Lightweight API contract focus (optional Angular status dashboard polling/SSE on `GET /api/v1/orders/{id}` showing live Saga step progression!).

## 14. Validation & Error Handling
Schema Registry / versioned event envelopes (`schemaVersion`, `eventId`, `traceId`, `occurredAt`); strict JSON schema checks before publish.

## 15. Unit Tests
Saga state transitions, compensating action logic, Resilience4j circuit breaker fallback tests.

## 16. Integration Tests
Testcontainers (**PostgreSQL + Kafka + Redis**) proving end-to-end happy path **AND** payment failure triggers `ReleaseStock` compensation!

## 17. End-to-End Tests
Smoke script submitting order through Gateway → verifying `PAID` + Notification log + simulated broker pause drains cleanly after restart.

## 18. Docker & Local Compose
Docker Compose orchestrating Gateway, 6 services, Kafka (KRaft single-node dev), Redis, 6 logical DBs (or PG schemas), Jaeger/Grafana.

## 19. CI/CD Pipeline
Per-service path-filtered GitHub Actions matrix builds + contract tests (backward-compatible Kafka event schemas!).

## 20. Deployment Strategy
Kubernetes Deployments + HPA driven by HTTP RPS & Kafka consumer lag (KEDA).

## 21. Logging & Monitoring
OpenTelemetry W3C `traceparent` propagated across **both HTTP and Kafka headers**, Prometheus lag alerts, Grafana dashboards.

## 22. Performance Considerations
Redis caches catalog reads; Kafka partitioning keyed by `orderId` scales consumer groups horizontally while keeping per-order ordering!

## 23. Security Controls
Internal mTLS / network policies blocking external access to domain services & Kafka; never expose secrets in event payloads.

## 24. Failure Scenarios
Poison pill → DLT after 3 backoff retries; broker outage → Outbox buffers safely; Payment hung → timeout + circuit breaker + Saga compensation!

## 25. Troubleshooting Guide
Paste `traceId` into Tempo/Jaeger waterfall to spot exact stalled service; inspect consumer lag & DLT payloads.

## 26. Key Trade-Offs
Orchestrated Saga adds a coordinator state machine but drastically simplifies auditing/debugging vs. tangled choreography; DB-per-service prevents distributed monoliths at higher ops cost.

## 27. Future Enhancements
Debezium CDC replacing polling outbox relay, gRPC internal lookups, CQRS read model for customer order history.

## 28. How to Explain This Project in an SDE-2 Interview
Walk cleanly through **dual-write prevention (Outbox)**, **at-least-once idempotency (`processed_events`)**, **DLT poison-pill handling**, and **Saga compensation**!
