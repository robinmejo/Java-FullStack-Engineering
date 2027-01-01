# Project 5 — Distributed Payment Processing Engine

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
High-reliability payment service specializing in **idempotency, duplicate webhook handling, payment state machines, bounded retries, recovery, reconciliation, immutable audit, and PCI-conscious security**.

## 2. Business Problem
External PSPs time out, send duplicate/out-of-order webhooks, and temporarily fail — naive implementations double-charge or silently drop confirmed payments.

## 3. Functional Requirements
- Charge/authorize/capture/refund APIs; idempotency keys; webhook ingestion with HMAC verification; explicit payment state machine; retry/DLT recovery; automated settlement reconciliation.

## 4. Non-Functional Requirements
- **Zero double-charges**; audit-complete state transitions; resilient recovery from PSP outages; p95 ingest < 250ms.

## 5. Roles & Permissions
- `MERCHANT_API` (scoped API key/OAuth2) · `FINANCE_OPS` (refunds, recon exceptions) · `AUDITOR` (read-only).

## 6. Architecture Diagram
![Distributed Payment Processing Engine Architecture](../../assets/projects/p5-distributed-payments-arch.svg)

## 7. Component Responsibilities
- Payment API + Idempotency Guard, State Machine Engine, Outbox + Kafka Relay, PSP Adapter (timeout + CB), Webhook Verifier, Recon Worker.

## 8. Database Schema (PostgreSQL 16)
```sql
CREATE TABLE payments (
    payment_id       UUID PRIMARY KEY,
    idempotency_key  VARCHAR(100) NOT NULL UNIQUE,
    payload_hash     CHAR(64) NOT NULL,
    amount_cents     BIGINT NOT NULL CHECK (amount_cents > 0),
    currency         CHAR(3) NOT NULL,
    state            VARCHAR(28) NOT NULL, -- INITIATED, PROCESSING, AUTHORIZED, CAPTURED, FAILED, UNKNOWN
    psp_ref          VARCHAR(120),
    updated_at       TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE payment_attempts (
    attempt_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    payment_id   UUID NOT NULL REFERENCES payments(payment_id),
    psp_status   VARCHAR(40),
    error_code   VARCHAR(40),
    created_at   TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE recon_discrepancies (
    id           BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    payment_id   UUID REFERENCES payments(payment_id),
    reason       VARCHAR(120) NOT NULL,
    resolved_at  TIMESTAMPTZ
);
```

## 9. ER Diagram
![Distributed Payment Processing Engine ER Diagram](../../assets/projects/p5-distributed-payments-er.svg)

## 10. API Specification
- `POST /api/v1/payments` (`Idempotency-Key` required) · `GET /api/v1/payments/{id}` · `POST /api/v1/payments/{id}/refund` · `POST /api/v1/webhooks/psp` (HMAC header!)

## 11. Authentication & Authorization
OAuth2 client credentials / scoped API keys hashed in DB; webhook endpoint verifies **HMAC-SHA256 signature + timestamp tolerance** with constant-time compare!

## 12. Backend Implementation (Spring Boot / Java 21)
```java
// Out-of-order / duplicate webhook guard: monotonic terminal-state check!
if (payment.isTerminal() && incomingEvent.isNonTerminal()) {
    log.info("Ignoring stale webhook event={} payment={} state={}", eventId, payment.id(), payment.state());
    return; // e.g., ignore late 'AUTHORIZED' after already 'CAPTURED'!
}
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Lightweight API-first contract + ops reconciliation dashboard spec (exceptions queue, retry/inspect timeline, zero raw card data!).

## 14. Validation & Error Handling
Exact minor currency units, valid state transitions only, HMAC signature & replay-window check (`<= 5 min`), payload hash match on idempotency replay.

## 15. Unit Tests
Every legal & illegal state transition, HMAC mismatch rejection, out-of-order webhook idempotency.

## 16. Integration Tests
Testcontainers PG + WireMock simulating PSP **timeout, 500, duplicate webhook, and delayed success** — proving zero double-charges!

## 17. End-to-End Tests
Automated suite checking `INITIATED → UNKNOWN → RECONCILED CAPTURED` recovery path.

## 18. Docker & Local Compose
Docker Compose with Payment Service, PostgreSQL 16, Kafka, WireMock PSP simulator.

## 19. CI/CD Pipeline
Strict security/secret scanning + contract/WireMock failure-injection suite in CI.

## 20. Deployment Strategy
Multi-AZ active deployment; strict egress firewall to PSP endpoints only.

## 21. Logging & Monitoring
Alert on stuck `UNKNOWN`/`PROCESSING` payments > 5m, webhook signature failures spike, recon discrepancy count > 0!

## 22. Performance Considerations
Short DB transactions (never hold DB lock during PSP HTTP call!); async webhook processing via Kafka after fast `200 OK` ack.

## 23. Security Controls
**PCI scope reduction:** never store raw PAN/CVV — tokenize via PSP directly from browser! Redact all headers/tokens in logs.

## 24. Failure Scenarios
PSP times out after actually charging card → state becomes `UNKNOWN` → **status-check worker** queries PSP with `idempotency_key` before ever retrying!

## 25. Troubleshooting Guide
Follow `payment_id` → `payment_attempts` timeline → PSP dashboard ref → recon job logs.

## 26. Key Trade-Offs
Exposing `PROCESSING`/`UNKNOWN` temporarily is vastly safer than prematurely returning `FAILED` and letting users retry into a double-charge!

## 27. Future Enhancements
Multi-PSP smart routing/failover, automated chargeback evidence workflow, ledger export to ERP.

## 28. How to Explain This Project in an SDE-2 Interview
This is pure SDE-2 gold: explain **`UNKNOWN` state handling**, **out-of-order webhook monotonicity**, **constant-time HMAC verification**, and **daily reconciliation**!
