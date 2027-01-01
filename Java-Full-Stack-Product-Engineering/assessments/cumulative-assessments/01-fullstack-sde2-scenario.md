# Cumulative Assessment — Full-Stack SDE-2 Production Scenario

## Prompt (90 Minutes, Closed Notes)
Design and debug an **Employee Salary Export & Department Transfer** feature serving 50k employees on **Angular 19 + Spring Boot 3.4 + Spring Security 6 + PostgreSQL 16**:
1. **API & Security:** Define exact endpoints, DTOs, RBAC + IDOR rules, and error `ProblemDetail` payloads.
2. **Database:** Design `employees`, `departments`, `export_jobs`, and `audit_logs` DDL + indexes + partial unique email constraint.
3. **Concurrency & Reliability:** Prevent concurrent transfer overwrites (`@Version`) and keep slow CSV exports **async** (no request thread/DB pool starvation!).
4. **Angular UI:** Specify Signals + RxJS pipeline handling debounced search, single-flight JWT refresh, polling export status, and `OnPush` updates.
5. **Testing & Ops:** List exact JUnit 5, Testcontainers PG, negative security, Playwright E2E tests, Docker/K8s probes, and alerts.

*(Cross-check your design against [Project 1](../../17-Real-World-Projects/01-employee-management/README.md) and [Domain 09](../../09-Full-Stack-Architecture/04-complete-employee-request-flow.md).)*
