# Project 6 — Multi-Tenant SaaS Application

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
B2B SaaS platform (**Java 21, Spring Boot, PostgreSQL 16 RLS, Redis 7, Angular 19+**) demonstrating **strict tenant isolation, RBAC, subscription plans, usage metering, billing hooks, admin console, and multi-tenant observability**.

## 2. Business Problem
Serve thousands of independent customer organizations safely from shared infrastructure — where **one tenant NEVER sees another tenant's data**!

## 3. Functional Requirements
- Tenant signup/provisioning, user invites & RBAC, tenant-scoped resources, plan tiers (`FREE`, `PRO`, `ENTERPRISE`), usage metering/quotas, billing invoice events, platform super-admin console.

## 4. Non-Functional Requirements
- **Zero cross-tenant data leakage** (absolute invariant!); noisy-neighbor rate limiting; scalable to 10,000+ tenants cheaply.

## 5. Roles & Permissions
- `TENANT_OWNER` / `TENANT_ADMIN` / `TENANT_MEMBER` (scoped strictly to JWT `tenant_id`!) · `PLATFORM_ADMIN` (audited impersonation/support only).

## 6. Architecture Diagram
![Multi-Tenant SaaS Application Architecture](../../assets/projects/p6-multi-tenant-saas-arch.svg)

## 7. Component Responsibilities
- Angular Tenant Portal (branding + plan/usage screens), `TenantContextFilter`, Spring Boot Core/Metering/Billing, PostgreSQL 16 **Discriminator + Row-Level Security (RLS)**, Redis per-tenant rate limiter.

## 8. Database Schema (PostgreSQL 16)
```sql
CREATE TABLE tenants (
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
);
```

## 9. ER Diagram
![Multi-Tenant SaaS Application ER Diagram](../../assets/projects/p6-multi-tenant-saas-er.svg)

## 10. API Specification
- `POST /api/v1/tenants/signup` · `GET /api/v1/projects` · `POST /api/v1/projects` (enforces plan quota!) · `GET /api/v1/billing/usage` · `POST /api/v1/webhooks/stripe`

## 11. Authentication & Authorization
**Extract `tenant_id` strictly from verified JWT claim** — **NEVER** trust a client-supplied `X-Tenant-Id` header or URL query param alone!

## 12. Backend Implementation (Spring Boot / Java 21)
```java
// Set PostgreSQL session tenant safely ONLY for the current local transaction (`SET LOCAL`):
jdbc.update("SELECT set_config('app.current_tenant_id', ?, true)", tenantId.toString());
// 3rd arg `true` = transaction-local (resets automatically on commit/rollback so HikariCP pool NEVER leaks tenants!)
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Angular SaaS shell displaying current workspace, plan usage meters, quota-limit upgrade prompt (`402`/`429`), invite-member modal, strict reset of in-memory Signals on workspace switch/logout!

## 14. Validation & Error Handling
Quota enforcement inside atomic check, unique email per tenant (or global identity + membership junction), webhook HMAC validation.

## 15. Unit Tests
Plan quota boundary checks, RBAC matrix, tenant context cleanup on exception.

## 16. Integration Tests
**Mandatory Cross-Tenant Leak Test (Testcontainers PG):** seed Tenant A & Tenant B; authenticate as A; try reading/updating/deleting B's exact UUID → **MUST return empty/404 even if developer forgot `WHERE tenant_id = ?` (proven by PG RLS!)**

## 17. End-to-End Tests
Signup tenant A → create project → logout → signup tenant B → verify zero visibility into tenant A → hit free-tier limit → upgrade plan.

## 18. Docker & Local Compose
Compose with Angular Nginx, Spring Boot, PostgreSQL 16 (running as **non-superuser app role** so RLS actually enforces!), Redis 7.

## 19. CI/CD Pipeline
Automated cross-tenant isolation integration test blocks merge on any failure!

## 20. Deployment Strategy
Shared EKS/ECS + RDS PG Multi-AZ; enterprise tier option to migrate giant tenants onto dedicated DB cells later (cell-based architecture!).

## 21. Logging & Monitoring
Per-tenant rate-limit hit counters, slow queries tagged with tenant tier (avoid unbounded `tenant_id` Prometheus label cardinality — log `tenant_id` in structured logs instead!).

## 22. Performance Considerations
Composite indexes always lead with **`tenant_id` leftmost prefix**! Per-tenant Redis token bucket stops one noisy neighbor saturating everyone.

## 23. Security Controls
Non-superuser DB role for RLS, `set_config(..., true)` local scope (never leak on pooled connections!), strict logout state wipe in Angular.

## 24. Failure Scenarios
Forgot `tenant_id` in new JPA query → PG RLS catches it cleanly as defense-in-depth! Stripe webhook delayed → grace period before suspending tenant.

## 25. Troubleshooting Guide
Reproduce with `tenant_id` filter in structured JSON logs; confirm DB connection role does not hold `BYPASSRLS`!

## 26. Key Trade-Offs
**3 tenancy models compared:** Discriminator + RLS (cheapest, easiest ops, shared blast radius) vs Schema-per-tenant (migration pain at 5,000+ schemas!) vs DB-per-tenant (strongest isolation, highest cost — reserve for regulated Enterprise tier!).

## 27. Future Enhancements
SSO/SAML per enterprise tenant, custom domains, cell-based sharding, metered Stripe Billing sync.

## 28. How to Explain This Project in an SDE-2 Interview
Contrast all **3 multi-tenancy models** cleanly, explain **why `set_config(..., true)` matters with HikariCP**, and emphasize **automated cross-tenant leak tests**!
