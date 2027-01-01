"""Write Batch 12: Domain 17 — Six Real-World Projects (All 28 Required Sections Each)."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering" / "17-Real-World-Projects"


def project_doc(p: dict) -> str:
    return f"""# Project {p['num']} — {p['title']}

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
{p['overview']}

## 2. Business Problem
{p['problem']}

## 3. Functional Requirements
{p['fr']}

## 4. Non-Functional Requirements
{p['nfr']}

## 5. Roles & Permissions
{p['roles']}

## 6. Architecture Diagram
![{p['title']} Architecture](../../assets/projects/{p['slug']}-arch.svg)

## 7. Component Responsibilities
{p['components']}

## 8. Database Schema (PostgreSQL 16)
```sql
{p['sql']}
```

## 9. ER Diagram
![{p['title']} ER Diagram](../../assets/projects/{p['slug']}-er.svg)

## 10. API Specification
{p['apis']}

## 11. Authentication & Authorization
{p['auth']}

## 12. Backend Implementation (Spring Boot / Java 21)
```java
{p['backend_java']}
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
{p['frontend']}

## 14. Validation & Error Handling
{p['validation']}

## 15. Unit Tests
{p['unit_tests']}

## 16. Integration Tests
{p['it_tests']}

## 17. End-to-End Tests
{p['e2e_tests']}

## 18. Docker & Local Compose
{p['docker']}

## 19. CI/CD Pipeline
{p['cicd']}

## 20. Deployment Strategy
{p['deploy']}

## 21. Logging & Monitoring
{p['obs']}

## 22. Performance Considerations
{p['perf']}

## 23. Security Controls
{p['security']}

## 24. Failure Scenarios
{p['failures']}

## 25. Troubleshooting Guide
{p['troubleshooting']}

## 26. Key Trade-Offs
{p['tradeoffs']}

## 27. Future Enhancements
{p['enhancements']}

## 28. How to Explain This Project in an SDE-2 Interview
{p['interview']}
"""


PROJECTS = [
    dict(
        folder="01-employee-management", num="1", slug="p1-employee", title="Employee Management System",
        overview="Full-stack enterprise HR portal built with **Java 21, Spring Boot 3.4, Spring Data JPA, PostgreSQL 16, Spring Security 6 (JWT + RBAC), and Angular 19+** (standalone + Signals + RxJS).",
        problem="Replace fragmented spreadsheets with a single audited, role-restricted system for employee records, departments, search, and lifecycle changes.",
        fr="- CRUD for Employees & Departments; soft delete + audit trail; live search/filter/sort/pagination; role-based access (`ADMIN`, `HR`, `EMPLOYEE`); department transfer with optimistic locking.",
        nfr="- Search p95 < 200ms at 100k rows; 99.9% uptime; zero PII leaks in logs; strict RBAC + auditability.",
        roles="- `ADMIN`: full CRUD + role management + audit view.\n- `HR`: create/edit/transfer employees & view dept reports.\n- `EMPLOYEE`: view/edit own profile fields only (never salary or others!).",
        components="- **Angular SPA:** Standalone feature routes (`employees`, `departments`, `login`), Signals store, `jwtRefreshInterceptor`, `roleGuard`.\n- **Spring Boot API:** Controller (DTOs) → Service (`@Transactional`) → Repository (DTO projection) → Flyway PG migrations → `AuditLogService`.",
        sql="""CREATE TABLE departments (
    department_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    code          VARCHAR(20) NOT NULL UNIQUE,
    name          VARCHAR(100) NOT NULL,
    status        VARCHAR(20) NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE','ARCHIVED'))
);

CREATE TABLE employees (
    employee_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    department_id BIGINT NOT NULL REFERENCES departments(department_id),
    full_name     VARCHAR(120) NOT NULL,
    email         VARCHAR(150) NOT NULL,
    role          VARCHAR(20) NOT NULL CHECK (role IN ('ADMIN','HR','EMPLOYEE')),
    salary_cents  BIGINT NOT NULL CHECK (salary_cents >= 0),
    version       BIGINT NOT NULL DEFAULT 0,
    deleted_at    TIMESTAMPTZ,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_employees_dept ON employees(department_id);
CREATE UNIQUE INDEX uq_employees_active_email ON employees(LOWER(email)) WHERE deleted_at IS NULL;

CREATE TABLE audit_logs (
    audit_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    actor_id    BIGINT NOT NULL,
    action      VARCHAR(50) NOT NULL,
    entity_ref  VARCHAR(100) NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);""",
        apis="- `POST /api/v1/auth/login` · `POST /api/v1/auth/refresh`\n- `GET /api/v1/employees?search=&deptId=&page=0&size=20&sort=fullName,asc`\n- `POST /api/v1/employees` · `PUT /api/v1/employees/{id}/transfer` (`version` check → `409` on conflict!) · `DELETE /api/v1/employees/{id}` (soft delete)",
        auth="Stateless short-lived Access JWT (in Angular memory) + rotating opaque Refresh Token in `HttpOnly; Secure; SameSite=Lax` cookie; `@PreAuthorize` + owner check on self-profile.",
        backend_java="""@Transactional
public EmployeeResponse transfer(long empId, long targetDeptId, long expectedVersion, long actorId) {
    Employee emp = empRepo.findById(empId).orElseThrow(() -> new NotFoundException("Employee", empId));
    if (!Objects.equals(emp.getVersion(), expectedVersion)) {
        throw new OptimisticConflictException("Record was modified by another user; please refresh.");
    }
    Department target = deptRepo.findActiveById(targetDeptId)
            .orElseThrow(() -> new NotFoundException("Active department", targetDeptId));
    emp.transferTo(target);
    auditRepo.save(AuditLog.of(actorId, "EMPLOYEE_TRANSFERRED", empId + "->" + targetDeptId));
    return EmployeeResponse.from(emp);
}""",
        frontend="Standalone `EmployeeListComponent` (Signals + `OnPush` + `@for (...; track emp.id)`), Reactive Form modal with field-level `ProblemDetail` errors, `authGuard` & `roleGuard`, typeahead search via `debounceTime(300)` + `switchMap`.",
        validation="Jakarta `@Valid` on DTO records; allowlisted `sort` fields; `salary_cents >= 0`; RFC 7807 `ProblemDetail` JSON returned from `@RestControllerAdvice`.",
        unit_tests="JUnit 5 + Mockito testing transfer rules, archived department rejection, version conflict, salary bounds, and mapper conversions.",
        it_tests="Testcontainers PostgreSQL 16 verifying partial unique index (soft-deleted email reuse!), zero N+1 query count on paginated search, `401`/`403` security rules, and concurrent transfer `409`.",
        e2e_tests="Playwright flow: HR login → create employee → search → transfer → verify audit log → employee role denied salary/admin routes.",
        docker="Multi-stage JRE 21 Alpine backend + Nginx Angular SPA + `postgres:16-alpine` with healthcheck & named volume.",
        cicd="GitHub Actions: `mvn verify` (unit + Testcontainers) + `npm ci && npm test && npm run build` + Trivy/Sonar scan + Docker push.",
        deploy="Nginx/CloudFront single-origin routing (`/` SPA, `/api/` Boot); Flyway Expand-and-Contract migrations.",
        obs="Structured JSON logs with `MDC traceId`, `/actuator/health/liveness|readiness`, Micrometer HTTP p95 & HikariCP pool gauges.",
        perf="DTO projections (no N+1), indexed FK `department_id`, bounded `Pageable` (`max=100`), Angular lazy routes + `OnPush`.",
        security="BCrypt(12), refresh token SHA-256 hashing + family revocation, IDOR protection, CSP/HSTS/nosniff, zero secrets in Git.",
        failures="Concurrent HR edit (`409` UX refresh prompt); expired access JWT mid-form (single-flight refresh retries seamlessly); DB transient blip (readiness ejects pod).",
        troubleshooting="Filter logs by `X-Correlation-Id`; inspect Hibernate SQL count if search slows; check Network tab preflight/401/403 status.",
        tradeoffs="Offset pagination chosen for small HR tables (admin jump-to-page UX) vs. keyset pagination if table grows into multi-million rows; modular monolith over microservices keeps ACID simple!",
        enhancements="Org-chart recursive CTE view, bulk CSV import via async job, S3 pre-signed avatar/resume uploads, SSO (OIDC/Keycloak).",
        interview="Emphasize **why** you used partial unique indexes for soft deletes, DTO projections to kill N+1, `@Version` optimistic locking, and single-flight JWT refresh — real production engineering!",
    ),
    dict(
        folder="02-secure-banking", num="2", slug="p2-banking", title="Secure Banking Application",
        overview="Financial-grade core banking portal (**Java 21, Spring Boot, PostgreSQL 16, Angular 19+, Spring Security**) prioritizing **ledger correctness, zero double-spend, concurrency safety, and immutable auditability**.",
        problem="Eliminate lost updates, duplicate transfers on network retries, floating-point penny drift, and mutable balance corruption.",
        fr="- User onboarding/login, account creation, balance & paginated statement view, **idempotent internal transfers**, immutable double-entry ledger, reversal (never delete!), RBAC (`CUSTOMER`, `AUDITOR`, `ADMIN`).",
        nfr="- **Strong ACID (CP)**; zero lost/duplicated transfers; p95 transfer < 300ms; full regulatory audit trail.",
        roles="- `CUSTOMER`: own accounts & transfers only.\n- `AUDITOR`: read-only ledger/audit inspection.\n- `ADMIN`: freeze/unfreeze accounts (maker-checker for adjustments).",
        components="- Auth/Security layer, Transfer Orchestrator (`Idempotency-Key`), Deterministic Account Locker, Double-Entry Ledger Writer, Angular Account/Transfer UI.",
        sql="""CREATE TABLE accounts (
    account_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    owner_user_id BIGINT NOT NULL,
    currency      CHAR(3) NOT NULL,
    balance_cents BIGINT NOT NULL CHECK (balance_cents >= 0),
    status        VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    version       BIGINT NOT NULL DEFAULT 0
);
CREATE TABLE idempotency_keys (
    idem_key      VARCHAR(80) PRIMARY KEY,
    user_id       BIGINT NOT NULL,
    payload_hash  CHAR(64) NOT NULL,
    response_json JSONB,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE ledger_entries (
    entry_id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    txn_id        UUID NOT NULL,
    account_id    BIGINT NOT NULL REFERENCES accounts(account_id),
    direction     VARCHAR(6) NOT NULL CHECK (direction IN ('DEBIT','CREDIT')),
    amount_cents  BIGINT NOT NULL CHECK (amount_cents > 0),
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_ledger_acct_created ON ledger_entries(account_id, created_at DESC, entry_id DESC);""",
        apis="- `POST /api/v1/transfers` (Header: `Idempotency-Key` **mandatory!**)\n- `GET /api/v1/accounts/{id}/statements?cursor=&limit=20`",
        auth="JWT + short TTL + step-up/OTP verification hook for high-value transfers; strict SQL ownership filter `owner_user_id = :callerId` preventing IDOR!",
        backend_java="""// Always lock accounts in ascending ID order to eliminate circular-wait deadlocks!
long first = Math.min(fromId, toId), second = Math.max(fromId, toId);
List<Account> locked = accountRepo.findTwoForUpdate(first, second); // ORDER BY account_id FOR UPDATE
Account src = first == fromId ? locked.get(0) : locked.get(1);
Account dst = first == toId ? locked.get(0) : locked.get(1);
if (!src.getCurrency().equals(dst.getCurrency())) throw new CurrencyMismatchException();
if (src.getBalanceCents() < amountCents) throw new InsufficientFundsException();
src.debit(amountCents);
dst.credit(amountCents);
UUID txnId = UUID.randomUUID();
ledgerRepo.saveAll(List.of(LedgerEntry.debit(txnId, fromId, amountCents), LedgerEntry.credit(txnId, toId, amountCents)));""",
        frontend="Angular Transfer form generates a **UUID `Idempotency-Key` per user submit intent**, disables button (`exhaustMap` prevents double-click!), renders clear `409`/`422`/`503` guidance, cursor-paginated statements.",
        validation="Positive `amount_cents`, same-account transfer rejected, currency match enforced, `Idempotency-Key` + SHA-256 payload hash mismatch → `422 Unprocessable Entity`.",
        unit_tests="Double-entry sum invariant (`debit == credit`), insufficient funds, currency mismatch, payload-hash tampering.",
        it_tests="Testcontainers PG **concurrency stress**: 20 simultaneous opposing transfers `A→B` and `B→A` → **zero deadlocks, total system balance strictly conserved!**",
        e2e_tests="Customer transfers funds, double-clicks Pay, refreshes statement — strictly **1 transfer** posted.",
        docker="Docker Compose with PostgreSQL 16 (configured `statement_timeout`, `idle_in_transaction_session_timeout`) + Spring Boot + Angular Nginx.",
        cicd="Automated CI security scan (SAST + CVE check) + mandatory Testcontainers concurrency suite before merge.",
        deploy="Blue-green deploy; strict RDS Multi-AZ + KMS encryption + PITR backups tested quarterly.",
        obs="Track transfer success/conflict/insufficient-funds rates, lock wait duration, daily automated **reconciliation alert** checking `accounts.balance == SUM(ledger_entries)`!",
        perf="Keyset cursor pagination on `ledger_entries` `(created_at DESC, entry_id DESC)`; monthly partitioning for old ledger rows.",
        security="Zero PAN/secrets logged, strict IDOR tests on every account/statement endpoint, maker-checker admin controls.",
        failures="Deadlock `40P01` (prevented by sorted locking + bounded retry fallback); client timeout mid-transfer (safe replay via `Idempotency-Key`!).",
        troubleshooting="Inspect `pg_stat_activity` + `pg_locks` if latency spikes; verify `SUM(CREDIT) - SUM(DEBIT)` reconciliation report.",
        tradeoffs="Pessimistic `SELECT ... FOR UPDATE` in sorted order beats optimistic `@Version` under *heavy* contention on hot settlement accounts (fewer wasted retries!).",
        enhancements="External ACH/UPI rails via async Saga, scheduled recurring transfers, multi-currency FX quote locking, fraud rules engine.",
        interview="Lead with the **3 financial invariants**: minor integer units (no floats!), sorted-ID locking (zero deadlocks!), and `Idempotency-Key` + immutable double-entry ledger!",
    ),
    dict(
        folder="03-ecommerce-application", num="3", slug="p3-ecommerce", title="Full-Stack E-Commerce Application",
        overview="Complete storefront + admin console (**Java 21, Spring Boot, PostgreSQL 16, Redis 7, Angular 19+**) demonstrating **catalog search, carts, atomic inventory reservation, checkout, simulated payment, and order tracking**.",
        problem="Support smooth shopping UX while guaranteeing zero overselling, server-side price integrity, and fast search.",
        fr="- Product catalog/categories/search, cart management, checkout with server-side totals, stock reservation, payment simulation, order tracking lifecycle, admin catalog/order console.",
        nfr="- Read-heavy browsing p95 < 150ms; strict zero overselling on checkout; resilient cart sessions.",
        roles="- `CUSTOMER` (browse, cart, own orders) · `ADMIN` (catalog, stock, order fulfillment).",
        components="- Angular Storefront & Admin lazy routes; Catalog Service; Redis Cart; Order/Checkout Service; Atomic Inventory Updater; Payment Simulator; Outbox Email Notifier.",
        sql="""CREATE TABLE products (
    product_id  BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku         VARCHAR(40) NOT NULL UNIQUE,
    name        VARCHAR(200) NOT NULL,
    price_cents BIGINT NOT NULL CHECK (price_cents >= 0),
    active      BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE inventory (
    product_id BIGINT PRIMARY KEY REFERENCES products(product_id),
    available  INT NOT NULL CHECK (available >= 0),
    reserved   INT NOT NULL CHECK (reserved >= 0),
    version    BIGINT NOT NULL DEFAULT 0
);
CREATE TABLE orders (
    order_id    UUID PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    state       VARCHAR(24) NOT NULL,
    total_cents BIGINT NOT NULL CHECK (total_cents >= 0),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE order_items (
    order_id         UUID NOT NULL REFERENCES orders(order_id),
    product_id       BIGINT NOT NULL REFERENCES products(product_id),
    quantity         INT NOT NULL CHECK (quantity > 0),
    unit_price_cents BIGINT NOT NULL, -- historical snapshot!
    PRIMARY KEY (order_id, product_id)
);""",
        apis="- `GET /api/v1/products?q=&category=&page=` · `POST /api/v1/cart/items` · `POST /api/v1/orders` (`Idempotency-Key`) · `GET /api/v1/orders/{id}` · `POST /api/v1/admin/products`",
        auth="JWT + RBAC separating public catalog browse from authenticated cart/orders and `ROLE_ADMIN` endpoints.",
        backend_java="""// Never trust client-supplied prices! Recompute total from DB and reserve atomically:
int updated = jdbc.update(\"\"\"
    UPDATE inventory SET available = available - ?, reserved = reserved + ?, version = version + 1
    WHERE product_id = ? AND available >= ?
    \"\"\", qty, qty, productId, qty);
if (updated == 0) throw new OutOfStockException(productId);""",
        frontend="Angular storefront with Signals cart badge, debounced product search, guarded checkout, order-tracking timeline stepper, lazy-loaded Admin dashboard.",
        validation="Positive quantities, max cart items, server-side recomputed totals & discounts, strict order state machine guards.",
        unit_tests="Order state transitions, cart total rounding, coupon eligibility rules, server-side price snapshot.",
        it_tests="Testcontainers PG: **50 concurrent checkout requests for 5 items → strictly 5 succeed, 45 receive `409 OutOfStock`!**",
        e2e_tests="Browse → add to cart → checkout → simulated payment → order status history visible.",
        docker="Compose stack: Angular Nginx + Spring Boot + PostgreSQL 16 + Redis 7.",
        cicd="GitHub Actions running backend tests, frontend build/tests, Docker build & CVE scan.",
        deploy="CDN + S3 for product images (pre-signed admin uploads); CloudFront/ALB for SPA + API.",
        obs="Track cart conversion funnel, checkout latency, out-of-stock 409 spikes, and stuck `PENDING` orders alert.",
        perf="Redis cache-aside for hot catalog pages (with jittered TTL); GIN/trigram or OpenSearch index for text search.",
        security="Recompute all prices server-side, verify order ownership on every read, rate-limit checkout bots.",
        failures="Abandoned reservation cleanup job (releases `reserved → available` after TTL); payment failure compensates stock cleanly.",
        troubleshooting="Reconcile `inventory.reserved` against active `HELD` orders if counts drift.",
        tradeoffs="Reserve at checkout (not add-to-cart) prevents hoarding DoS; snapshot `unit_price_cents` onto `order_items` guarantees invoice immutability.",
        enhancements="Multi-warehouse allocation, OpenSearch faceted search, reviews/ratings, returns & refunds Saga.",
        interview="Highlight **atomic conditional SQL stock updates**, price snapshotting, and TTL reservation cleanup!",
    ),
    dict(
        folder="04-microservices-order-management", num="4", slug="p4-microservices-order", title="Microservices Order Management",
        overview="Event-driven **7-service architecture** (`API Gateway`, `User`, `Product`, `Order`, `Inventory`, `Payment`, `Notification`) built with **Spring Boot 3, Apache Kafka (KRaft), Redis 7, PostgreSQL 16 (DB-per-service), OpenTelemetry, and Resilience4j**.",
        problem="Scale independent domain teams and isolate failures (e.g., slow Notification/Payment must never take down Product browsing or Order intake!).",
        fr="- Distributed order workflow orchestrated via **Saga + Transactional Outbox**; idempotent Kafka consumers; Dead Letter Topics; real-time order status query; Redis caching & rate limiting.",
        nfr="- Independent deployments; eventual consistency SLA (<5s order confirmation); zero lost events on broker restart; distributed trace visibility.",
        roles="- `USER` (browse/order/track) · `ADMIN` (catalog/ops/DLT replay).",
        components="- **API Gateway:** TLS, JWT verify, rate limit, routing.\n- **6 Domain Services:** Each owns a private PostgreSQL DB — zero shared tables!\n- **Kafka Backbone:** `orders.events`, `inventory.events`, `payments.events`, + `.dlt` topics.",
        sql="""-- Inside Order Service DB (same pattern inside Inventory & Payment DBs):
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
);""",
        apis="- Public via Gateway: `POST /api/v1/orders` (`202 Accepted` or `201 PENDING` + `Location`) · `GET /api/v1/orders/{id}` · `GET /api/v1/products`\n- Internal async events (JSON Schema / Avro): `OrderCreated`, `StockReserved`, `StockFailed`, `PaymentCharged`, `PaymentFailed`, `OrderCancelled`.",
        auth="Gateway validates JWT via JWKS & forwards trusted signed/internal context headers; services verify scopes independently (defense-in-depth!).",
        backend_java="""@Transactional
public void handleStockReserved(OrderEvent event) {
    // Idempotent consumer guard inside SAME DB transaction!
    int inserted = jdbc.update(
        "INSERT INTO processed_events(event_id) VALUES (?) ON CONFLICT DO NOTHING",
        event.eventId());
    if (inserted == 0) return; // duplicate redelivery safely skipped!

    Order order = orderRepo.findById(event.orderId()).orElseThrow();
    order.markStockReserved();
    outboxRepo.save(OutboxEvent.of("ORDER", order.getId(), "ChargePaymentRequested", order));
}""",
        frontend="Lightweight API contract focus (optional Angular status dashboard polling/SSE on `GET /api/v1/orders/{id}` showing live Saga step progression!).",
        validation="Schema Registry / versioned event envelopes (`schemaVersion`, `eventId`, `traceId`, `occurredAt`); strict JSON schema checks before publish.",
        unit_tests="Saga state transitions, compensating action logic, Resilience4j circuit breaker fallback tests.",
        it_tests="Testcontainers (**PostgreSQL + Kafka + Redis**) proving end-to-end happy path **AND** payment failure triggers `ReleaseStock` compensation!",
        e2e_tests="Smoke script submitting order through Gateway → verifying `PAID` + Notification log + simulated broker pause drains cleanly after restart.",
        docker="Docker Compose orchestrating Gateway, 6 services, Kafka (KRaft single-node dev), Redis, 6 logical DBs (or PG schemas), Jaeger/Grafana.",
        cicd="Per-service path-filtered GitHub Actions matrix builds + contract tests (backward-compatible Kafka event schemas!).",
        deploy="Kubernetes Deployments + HPA driven by HTTP RPS & Kafka consumer lag (KEDA).",
        obs="OpenTelemetry W3C `traceparent` propagated across **both HTTP and Kafka headers**, Prometheus lag alerts, Grafana dashboards.",
        perf="Redis caches catalog reads; Kafka partitioning keyed by `orderId` scales consumer groups horizontally while keeping per-order ordering!",
        security="Internal mTLS / network policies blocking external access to domain services & Kafka; never expose secrets in event payloads.",
        failures="Poison pill → DLT after 3 backoff retries; broker outage → Outbox buffers safely; Payment hung → timeout + circuit breaker + Saga compensation!",
        troubleshooting="Paste `traceId` into Tempo/Jaeger waterfall to spot exact stalled service; inspect consumer lag & DLT payloads.",
        tradeoffs="Orchestrated Saga adds a coordinator state machine but drastically simplifies auditing/debugging vs. tangled choreography; DB-per-service prevents distributed monoliths at higher ops cost.",
        enhancements="Debezium CDC replacing polling outbox relay, gRPC internal lookups, CQRS read model for customer order history.",
        interview="Walk cleanly through **dual-write prevention (Outbox)**, **at-least-once idempotency (`processed_events`)**, **DLT poison-pill handling**, and **Saga compensation**!",
    ),
    dict(
        folder="05-distributed-payment-processing", num="5", slug="p5-distributed-payments", title="Distributed Payment Processing Engine",
        overview="High-reliability payment service specializing in **idempotency, duplicate webhook handling, payment state machines, bounded retries, recovery, reconciliation, immutable audit, and PCI-conscious security**.",
        problem="External PSPs time out, send duplicate/out-of-order webhooks, and temporarily fail — naive implementations double-charge or silently drop confirmed payments.",
        fr="- Charge/authorize/capture/refund APIs; idempotency keys; webhook ingestion with HMAC verification; explicit payment state machine; retry/DLT recovery; automated settlement reconciliation.",
        nfr="- **Zero double-charges**; audit-complete state transitions; resilient recovery from PSP outages; p95 ingest < 250ms.",
        roles="- `MERCHANT_API` (scoped API key/OAuth2) · `FINANCE_OPS` (refunds, recon exceptions) · `AUDITOR` (read-only).",
        components="- Payment API + Idempotency Guard, State Machine Engine, Outbox + Kafka Relay, PSP Adapter (timeout + CB), Webhook Verifier, Recon Worker.",
        sql="""CREATE TABLE payments (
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
);""",
        apis="- `POST /api/v1/payments` (`Idempotency-Key` required) · `GET /api/v1/payments/{id}` · `POST /api/v1/payments/{id}/refund` · `POST /api/v1/webhooks/psp` (HMAC header!)",
        auth="OAuth2 client credentials / scoped API keys hashed in DB; webhook endpoint verifies **HMAC-SHA256 signature + timestamp tolerance** with constant-time compare!",
        backend_java="""// Out-of-order / duplicate webhook guard: monotonic terminal-state check!
if (payment.isTerminal() && incomingEvent.isNonTerminal()) {
    log.info("Ignoring stale webhook event={} payment={} state={}", eventId, payment.id(), payment.state());
    return; // e.g., ignore late 'AUTHORIZED' after already 'CAPTURED'!
}""",
        frontend="Lightweight API-first contract + ops reconciliation dashboard spec (exceptions queue, retry/inspect timeline, zero raw card data!).",
        validation="Exact minor currency units, valid state transitions only, HMAC signature & replay-window check (`<= 5 min`), payload hash match on idempotency replay.",
        unit_tests="Every legal & illegal state transition, HMAC mismatch rejection, out-of-order webhook idempotency.",
        it_tests="Testcontainers PG + WireMock simulating PSP **timeout, 500, duplicate webhook, and delayed success** — proving zero double-charges!",
        e2e_tests="Automated suite checking `INITIATED → UNKNOWN → RECONCILED CAPTURED` recovery path.",
        docker="Docker Compose with Payment Service, PostgreSQL 16, Kafka, WireMock PSP simulator.",
        cicd="Strict security/secret scanning + contract/WireMock failure-injection suite in CI.",
        deploy="Multi-AZ active deployment; strict egress firewall to PSP endpoints only.",
        obs="Alert on stuck `UNKNOWN`/`PROCESSING` payments > 5m, webhook signature failures spike, recon discrepancy count > 0!",
        perf="Short DB transactions (never hold DB lock during PSP HTTP call!); async webhook processing via Kafka after fast `200 OK` ack.",
        security="**PCI scope reduction:** never store raw PAN/CVV — tokenize via PSP directly from browser! Redact all headers/tokens in logs.",
        failures="PSP times out after actually charging card → state becomes `UNKNOWN` → **status-check worker** queries PSP with `idempotency_key` before ever retrying!",
        troubleshooting="Follow `payment_id` → `payment_attempts` timeline → PSP dashboard ref → recon job logs.",
        tradeoffs="Exposing `PROCESSING`/`UNKNOWN` temporarily is vastly safer than prematurely returning `FAILED` and letting users retry into a double-charge!",
        enhancements="Multi-PSP smart routing/failover, automated chargeback evidence workflow, ledger export to ERP.",
        interview="This is pure SDE-2 gold: explain **`UNKNOWN` state handling**, **out-of-order webhook monotonicity**, **constant-time HMAC verification**, and **daily reconciliation**!",
    ),
    dict(
        folder="06-multi-tenant-saas", num="6", slug="p6-multi-tenant-saas", title="Multi-Tenant SaaS Application",
        overview="B2B SaaS platform (**Java 21, Spring Boot, PostgreSQL 16 RLS, Redis 7, Angular 19+**) demonstrating **strict tenant isolation, RBAC, subscription plans, usage metering, billing hooks, admin console, and multi-tenant observability**.",
        problem="Serve thousands of independent customer organizations safely from shared infrastructure — where **one tenant NEVER sees another tenant's data**!",
        fr="- Tenant signup/provisioning, user invites & RBAC, tenant-scoped resources, plan tiers (`FREE`, `PRO`, `ENTERPRISE`), usage metering/quotas, billing invoice events, platform super-admin console.",
        nfr="- **Zero cross-tenant data leakage** (absolute invariant!); noisy-neighbor rate limiting; scalable to 10,000+ tenants cheaply.",
        roles="- `TENANT_OWNER` / `TENANT_ADMIN` / `TENANT_MEMBER` (scoped strictly to JWT `tenant_id`!) · `PLATFORM_ADMIN` (audited impersonation/support only).",
        components="- Angular Tenant Portal (branding + plan/usage screens), `TenantContextFilter`, Spring Boot Core/Metering/Billing, PostgreSQL 16 **Discriminator + Row-Level Security (RLS)**, Redis per-tenant rate limiter.",
        sql="""CREATE TABLE tenants (
    tenant_id UUID PRIMARY KEY,
    slug      VARCHAR(60) NOT NULL UNIQUE,
    plan      VARCHAR(20) NOT NULL CHECK (plan IN ('FREE','PRO','ENTERPRISE')),
    status    VARCHAR(20) NOT NULL DEFAULT 'ACTIVE'
);
CREATE TABLE projects (
    project_id UUID PRIMARY KEY,
    tenant_id  UUID NOT NULL REFERENCES tenants(tenant_id),
    name       VARCHAR(150) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_projects_tenant ON projects(tenant_id, created_at DESC);

-- PostgreSQL Defense-in-Depth Row-Level Security (RLS)!
ALTER TABLE projects ENABLE ROW LEVEL SECURITY;
ALTER TABLE projects FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation_policy ON projects
    USING (tenant_id = current_setting('app.current_tenant_id', true)::uuid);

CREATE TABLE usage_events (
    event_id   BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    tenant_id  UUID NOT NULL,
    metric     VARCHAR(40) NOT NULL,
    units      INT NOT NULL CHECK (units > 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);""",
        apis="- `POST /api/v1/tenants/signup` · `GET /api/v1/projects` · `POST /api/v1/projects` (enforces plan quota!) · `GET /api/v1/billing/usage` · `POST /api/v1/webhooks/stripe`",
        auth="**Extract `tenant_id` strictly from verified JWT claim** — **NEVER** trust a client-supplied `X-Tenant-Id` header or URL query param alone!",
        backend_java="""// Set PostgreSQL session tenant safely ONLY for the current local transaction (`SET LOCAL`):
jdbc.update("SELECT set_config('app.current_tenant_id', ?, true)", tenantId.toString());
// 3rd arg `true` = transaction-local (resets automatically on commit/rollback so HikariCP pool NEVER leaks tenants!)""",
        frontend="Angular SaaS shell displaying current workspace, plan usage meters, quota-limit upgrade prompt (`402`/`429`), invite-member modal, strict reset of in-memory Signals on workspace switch/logout!",
        validation="Quota enforcement inside atomic check, unique email per tenant (or global identity + membership junction), webhook HMAC validation.",
        unit_tests="Plan quota boundary checks, RBAC matrix, tenant context cleanup on exception.",
        it_tests="**Mandatory Cross-Tenant Leak Test (Testcontainers PG):** seed Tenant A & Tenant B; authenticate as A; try reading/updating/deleting B's exact UUID → **MUST return empty/404 even if developer forgot `WHERE tenant_id = ?` (proven by PG RLS!)**",
        e2e_tests="Signup tenant A → create project → logout → signup tenant B → verify zero visibility into tenant A → hit free-tier limit → upgrade plan.",
        docker="Compose with Angular Nginx, Spring Boot, PostgreSQL 16 (running as **non-superuser app role** so RLS actually enforces!), Redis 7.",
        cicd="Automated cross-tenant isolation integration test blocks merge on any failure!",
        deploy="Shared EKS/ECS + RDS PG Multi-AZ; enterprise tier option to migrate giant tenants onto dedicated DB cells later (cell-based architecture!).",
        obs="Per-tenant rate-limit hit counters, slow queries tagged with tenant tier (avoid unbounded `tenant_id` Prometheus label cardinality — log `tenant_id` in structured logs instead!).",
        perf="Composite indexes always lead with **`tenant_id` leftmost prefix**! Per-tenant Redis token bucket stops one noisy neighbor saturating everyone.",
        security="Non-superuser DB role for RLS, `set_config(..., true)` local scope (never leak on pooled connections!), strict logout state wipe in Angular.",
        failures="Forgot `tenant_id` in new JPA query → PG RLS catches it cleanly as defense-in-depth! Stripe webhook delayed → grace period before suspending tenant.",
        troubleshooting="Reproduce with `tenant_id` filter in structured JSON logs; confirm DB connection role does not hold `BYPASSRLS`!",
        tradeoffs="**3 tenancy models compared:** Discriminator + RLS (cheapest, easiest ops, shared blast radius) vs Schema-per-tenant (migration pain at 5,000+ schemas!) vs DB-per-tenant (strongest isolation, highest cost — reserve for regulated Enterprise tier!).",
        enhancements="SSO/SAML per enterprise tenant, custom domains, cell-based sharding, metered Stripe Billing sync.",
        interview="Contrast all **3 multi-tenancy models** cleanly, explain **why `set_config(..., true)` matters with HikariCP**, and emphasize **automated cross-tenant leak tests**!",
    ),
]

REPO.mkdir(parents=True, exist_ok=True)
(REPO / "README.md").write_text("""# Domain 17 — Six Real-World Production-Style Projects

> Every project includes **all 28 required sections** (Overview → Interview Explanation), **2 verified SVG diagrams** (Architecture + ER Schema), PostgreSQL DDL, Java/Spring Boot & Angular implementation guidance, tests, Docker, CI/CD, security, failures, and trade-offs.

| # | Project | Primary Focus | Docs |
|---|---|---|---|
| 1 | Employee Management System | Full-stack CRUD, JWT/RBAC, DTO projection, optimistic locking, audit | [01-employee-management/](01-employee-management/README.md) |
| 2 | Secure Banking Application | Double-entry ledger, sorted locks, idempotency, financial correctness | [02-secure-banking/](02-secure-banking/README.md) |
| 3 | Full-Stack E-Commerce | Catalog, cart, atomic stock reserve, price snapshot, admin | [03-ecommerce-application/](03-ecommerce-application/README.md) |
| 4 | Microservices Order Management | 7 services, Kafka, Redis, Saga, Outbox, OTel, Resilience4j | [04-microservices-order-management/](04-microservices-order-management/README.md) |
| 5 | Distributed Payment Processing | Idempotency, `UNKNOWN` recovery, HMAC webhooks, reconciliation | [05-distributed-payment-processing/](05-distributed-payment-processing/README.md) |
| 6 | Multi-Tenant SaaS Application | Discriminator + PG RLS, quotas, usage metering, noisy-neighbor defense | [06-multi-tenant-saas/](06-multi-tenant-saas/README.md) |
""", encoding="utf-8")

for p in PROJECTS:
    d = REPO / p["folder"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "README.md").write_text(project_doc(p), encoding="utf-8")

print(f"Wrote all 6 projects (28 sections each) cleanly to {REPO}")
