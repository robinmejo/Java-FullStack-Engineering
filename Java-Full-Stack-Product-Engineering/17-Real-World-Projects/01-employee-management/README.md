# Project 1 — Employee Management System

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
Full-stack enterprise HR portal built with **Java 21, Spring Boot 3.4, Spring Data JPA, PostgreSQL 16, Spring Security 6 (JWT + RBAC), and Angular 19+** (standalone + Signals + RxJS).

## 2. Business Problem
Replace fragmented spreadsheets with a single audited, role-restricted system for employee records, departments, search, and lifecycle changes.

## 3. Functional Requirements
- CRUD for Employees & Departments; soft delete + audit trail; live search/filter/sort/pagination; role-based access (`ADMIN`, `HR`, `EMPLOYEE`); department transfer with optimistic locking.

## 4. Non-Functional Requirements
- Search p95 < 200ms at 100k rows; 99.9% uptime; zero PII leaks in logs; strict RBAC + auditability.

## 5. Roles & Permissions
- `ADMIN`: full CRUD + role management + audit view.
- `HR`: create/edit/transfer employees & view dept reports.
- `EMPLOYEE`: view/edit own profile fields only (never salary or others!).

## 6. Architecture Diagram
![Employee Management System Architecture](../../assets/projects/p1-employee-arch.svg)

## 7. Component Responsibilities
- **Angular SPA:** Standalone feature routes (`employees`, `departments`, `login`), Signals store, `jwtRefreshInterceptor`, `roleGuard`.
- **Spring Boot API:** Controller (DTOs) → Service (`@Transactional`) → Repository (DTO projection) → Flyway PG migrations → `AuditLogService`.

## 8. Database Schema (PostgreSQL 16)
```sql
CREATE TABLE departments (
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
);
```

## 9. ER Diagram
![Employee Management System ER Diagram](../../assets/projects/p1-employee-er.svg)

## 10. API Specification
- `POST /api/v1/auth/login` · `POST /api/v1/auth/refresh`
- `GET /api/v1/employees?search=&deptId=&page=0&size=20&sort=fullName,asc`
- `POST /api/v1/employees` · `PUT /api/v1/employees/{id}/transfer` (`version` check → `409` on conflict!) · `DELETE /api/v1/employees/{id}` (soft delete)

## 11. Authentication & Authorization
Stateless short-lived Access JWT (in Angular memory) + rotating opaque Refresh Token in `HttpOnly; Secure; SameSite=Lax` cookie; `@PreAuthorize` + owner check on self-profile.

## 12. Backend Implementation (Spring Boot / Java 21)
```java
@Transactional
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
}
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Standalone `EmployeeListComponent` (Signals + `OnPush` + `@for (...; track emp.id)`), Reactive Form modal with field-level `ProblemDetail` errors, `authGuard` & `roleGuard`, typeahead search via `debounceTime(300)` + `switchMap`.

## 14. Validation & Error Handling
Jakarta `@Valid` on DTO records; allowlisted `sort` fields; `salary_cents >= 0`; RFC 7807 `ProblemDetail` JSON returned from `@RestControllerAdvice`.

## 15. Unit Tests
JUnit 5 + Mockito testing transfer rules, archived department rejection, version conflict, salary bounds, and mapper conversions.

## 16. Integration Tests
Testcontainers PostgreSQL 16 verifying partial unique index (soft-deleted email reuse!), zero N+1 query count on paginated search, `401`/`403` security rules, and concurrent transfer `409`.

## 17. End-to-End Tests
Playwright flow: HR login → create employee → search → transfer → verify audit log → employee role denied salary/admin routes.

## 18. Docker & Local Compose
Multi-stage JRE 21 Alpine backend + Nginx Angular SPA + `postgres:16-alpine` with healthcheck & named volume.

## 19. CI/CD Pipeline
GitHub Actions: `mvn verify` (unit + Testcontainers) + `npm ci && npm test && npm run build` + Trivy/Sonar scan + Docker push.

## 20. Deployment Strategy
Nginx/CloudFront single-origin routing (`/` SPA, `/api/` Boot); Flyway Expand-and-Contract migrations.

## 21. Logging & Monitoring
Structured JSON logs with `MDC traceId`, `/actuator/health/liveness|readiness`, Micrometer HTTP p95 & HikariCP pool gauges.

## 22. Performance Considerations
DTO projections (no N+1), indexed FK `department_id`, bounded `Pageable` (`max=100`), Angular lazy routes + `OnPush`.

## 23. Security Controls
BCrypt(12), refresh token SHA-256 hashing + family revocation, IDOR protection, CSP/HSTS/nosniff, zero secrets in Git.

## 24. Failure Scenarios
Concurrent HR edit (`409` UX refresh prompt); expired access JWT mid-form (single-flight refresh retries seamlessly); DB transient blip (readiness ejects pod).

## 25. Troubleshooting Guide
Filter logs by `X-Correlation-Id`; inspect Hibernate SQL count if search slows; check Network tab preflight/401/403 status.

## 26. Key Trade-Offs
Offset pagination chosen for small HR tables (admin jump-to-page UX) vs. keyset pagination if table grows into multi-million rows; modular monolith over microservices keeps ACID simple!

## 27. Future Enhancements
Org-chart recursive CTE view, bulk CSV import via async job, S3 pre-signed avatar/resume uploads, SSO (OIDC/Keycloak).

## 28. How to Explain This Project in an SDE-2 Interview
Emphasize **why** you used partial unique indexes for soft deletes, DTO projections to kill N+1, `@Version` optimistic locking, and single-flight JWT refresh — real production engineering!
