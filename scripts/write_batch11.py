"""Write Batch 11: Domains 13 (Testing), 14 (DevOps/Cloud), 15 (Security), 16 (Engineering Practices) + Debugging Practice."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering"

def put(rel: str, text: str) -> None:
    p = REPO / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + "\n", encoding="utf-8")

# ---------------- DOMAIN 13: TESTING ----------------
put("13-Testing/README.md", """
# Domain 13 — Testing & Quality Engineering

## Navigation
- [01 — Testing Strategy, Pyramid & All 11 Test Types](01-testing-strategy-and-pyramid.md)
- [02 — JUnit 5 & Mockito (Fast Unit Tests)](02-junit5-and-mockito.md)
- [03 — Spring Boot Test, `MockMvc` & Testcontainers (Real PostgreSQL!)](03-spring-boot-test-mockmvc-testcontainers.md)
- [04 — REST Assured, Contract Testing & API Verification](04-rest-assured-and-contract-testing.md)
- [05 — Angular Testing & E2E Journeys](05-angular-and-e2e-testing.md)
- [06 — Performance, Load, Stress, Security Testing, SonarQube & Static Analysis](06-performance-security-sonarqube-static-analysis.md)
""")

put("13-Testing/01-testing-strategy-and-pyramid.md", """
# Testing Strategy, Pyramid & All 11 Test Types

| Test Type | What It Verifies | Speed | Cost | Best Layer |
|---|---|---|---|---|
| **Unit** | Single class/function rules & edge cases (mock I/O) | ms | Low | Many (base of pyramid!) |
| **Integration** | Real DB queries, constraints, migrations, Spring wiring, Kafka | s | Med | Focused slice/Testcontainers |
| **Functional** | End-to-end business behavior from API/UI perspective | s | Med | Core workflows |
| **End-to-End (E2E)** | Full browser → API → DB critical user journeys (Playwright) | 10s+ | High | Few critical paths only |
| **Regression** | Existing features stay unbroken after changes | — | — | Automated CI suite |
| **Smoke** | App boots, DB reachable, login works right after deploy | s | Low | Post-deploy gate |
| **Performance / Load / Stress** | Latency at normal RPS / expected peak / breaking point (k6/JMeter) | min | Med | Pre-release on prod-like env |
| **Contract** | Consumer/provider API schema stays compatible (OpenAPI/Pact) | s | Low | Microservices CI |
| **Security** | AuthZ/IDOR, injection, SAST/DAST, dependency CVEs | min | Med | Every PR + scheduled |

> **Remember:** 100% line coverage with zero meaningful assertions proves nothing! Assert **invariants, boundaries, errors, concurrency, and authorization denial (`401`/`403`)**.
""")

put("13-Testing/02-junit5-and-mockito.md", """
# JUnit 5 & Mockito (Fast, Clean Unit Tests)

```java
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import java.math.BigDecimal;
import java.util.Optional;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class TransferUnitTest {
    @Mock AccountRepository accountRepo;
    @InjectMocks TransferService service;

    @Test
    void rejectsTransferWhenSourceMissing() {
        when(accountRepo.findById(99L)).thenReturn(Optional.empty());
        assertThrows(AccountNotFoundException.class,
                () -> service.transfer(99L, 2L, new BigDecimal("100.00")));
        verify(accountRepo, never()).save(any());
    }

    @ParameterizedTest
    @ValueSource(strings = {"0.00", "-10.00"})
    void rejectsNonPositiveAmounts(String amt) {
        assertThrows(IllegalArgumentException.class,
                () -> service.transfer(1L, 2L, new BigDecimal(amt)));
    }
}
```
*(Reference JUnit 5/Mockito pattern — requires Maven test dependencies.)*
- **Anti-pattern:** Over-mocking your own value objects/records or asserting private implementation steps instead of observable behavior!
""")

put("13-Testing/03-spring-boot-test-mockmvc-testcontainers.md", """
# Spring Boot Test, `MockMvc` & Testcontainers (Real PostgreSQL!)

## Pick the Narrowest Slice First (Fast CI!)
- **`@WebMvcTest(EmployeeController.class)`:** Web layer only — routing, `@Valid`, JSON serialization, `ProblemDetail`, Security filters (`MockMvc`).
- **`@DataJpaTest` + Testcontainers PostgreSQL:** **Never trust H2 to test PostgreSQL!** H2 ignores PG partial unique indexes, `JSONB`, `FOR UPDATE SKIP LOCKED`, `ON CONFLICT`, and PG-specific SQL!
- **`@SpringBootTest` + Testcontainers:** Full context smoke + critical end-to-end transaction/security/concurrency flows.

```java
// Illustrative Testcontainers PG 16 pattern (Spring Boot 3.1+ @ServiceConnection):
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
@Testcontainers
class EmployeeApiIT {
    @Container
    @ServiceConnection
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:16-alpine");

    @Autowired MockMvc mockMvc; // (with @AutoConfigureMockMvc)

    @Test
    void unauthenticatedListReturns401() throws Exception {
        mockMvc.perform(get("/api/v1/employees"))
               .andExpect(status().isUnauthorized());
    }
}
```
""")

put("13-Testing/04-rest-assured-and-contract-testing.md", """
# REST Assured & Contract Testing

- **REST Assured:** Readable fluent DSL verifying live HTTP APIs (status, JSON path, headers, cookies, auth flows) against staging or Testcontainers random port.
```java
given()
    .contentType(ContentType.JSON)
    .body(Map.of("email", "bad", "fullName", ""))
.when()
    .post("/api/v1/employees")
.then()
    .statusCode(400)
    .body("errors.email", notNullValue());
```
- **Contract Testing (Consumer-Driven — Pact / Spring Cloud Contract / OpenAPI diff):** Catches breaking field renames/removals between Angular/OrderService and EmployeeService **in milliseconds during CI**, instead of exploding inside fragile shared staging E2E environments!
""")

put("13-Testing/05-angular-and-e2e-testing.md", """
# Angular Testing & End-to-End Journeys

- **Service tests:** `HttpTestingController` (`provideHttpClientTesting()`) verifies exact URL, method, headers (Bearer JWT!), query params, and error handling.
- **Component tests:** Test rendered DOM, Signal/input updates, user clicks, disabled submit buttons, and validation messages — **never** test private helper methods.
- **E2E (Playwright recommended):** Cover the top 5–8 revenue/security journeys (`login → create → search → role blocked → logout`); run against Docker Compose / ephemeral preview stack; record traces & screenshots on failure.
""")

put("13-Testing/06-performance-security-sonarqube-static-analysis.md", """
# Performance, Load, Stress, Security Testing & SonarQube

- **Load test (k6):** Validate p95/p99 latency and error rate at **expected peak RPS + 2× headroom**; run against isolated staging matching prod DB row counts (testing on 50 rows hides every missing index!).
- **Stress / Spike test:** Ramp past capacity to verify graceful degradation (`429`/`503`, circuit breaker opens, **zero data corruption!**) and clean recovery afterward.
- **Static Analysis & SonarQube:** Enforce **Clean as You Code** quality gates on new PR code (bugs, vulnerabilities, security hotspots, code smells, cognitive complexity, duplicated blocks) — **do not suppress rules blindly without justification!**
- **Java extras:** Checkstyle/Spotless (formatting), SpotBugs/ErrorProne (null/concurrency bugs), Trivy/OWASP Dependency-Check/Dependabot (known CVEs).
""")

# ---------------- DOMAIN 14: DEVOPS & CLOUD ----------------
put("14-DevOps-Cloud/README.md", """
# Domain 14 — DevOps, Containers, CI/CD & AWS Cloud

## Navigation
- [01 — Linux Fundamentals, Processes, Permissions & Networking](01-linux-and-networking/README.md)
- [02 — Git, GitHub, Maven (Primary) & Gradle (Reference)](02-git-maven-gradle/README.md)
- [03 — Docker, Multi-Stage Builds, Compose & Kubernetes](03-docker-and-kubernetes/README.md)
- [04 — CI/CD Pipelines: GitHub Actions & Jenkins](04-cicd-github-actions-jenkins/README.md)
- [05 — AWS Cloud, Observability & Terraform IaC](05-aws-cloud-and-observability/README.md)
- [06 — Hands-On Deployment: Spring Boot + Angular](06-hands-on-spring-angular-deployment.md)
""")

put("14-DevOps-Cloud/01-linux-and-networking/README.md", """
# Linux Fundamentals & Networking Essentials

| Area | Essential Commands / Concepts | Production Use |
|---|---|---|
| **Files & Permissions** | `ls -la`, `chmod 640`, `chown`, `tail -f`, `grep -rn`, `find` | Log reading, least-privilege non-root container files |
| **Processes & Resources** | `ps aux`, `top`/`htop`, `kill -15` (SIGTERM graceful!) vs `-9` (SIGKILL!), `free -h`, `df -h` | Debugging OOM/disk-full/hung JVM shutdown |
| **Env Vars** | `env`, `export`, `.env` (never commit!) | 12-factor config & secrets injection |
| **Networking** | `DNS` (A/AAAA/CNAME/TTL), `HTTP/1.1` vs `HTTP/2`, `HTTPS/TLS 1.3`, ports (`80/443/5432/6379/9092`), `curl -v`, `ss -tulpn`, `dig` | Proving DNS, TLS cert, firewall, or port-bind issues fast |
""")

put("14-DevOps-Cloud/02-git-maven-gradle/README.md", """
# Git, GitHub, Maven & Gradle

- **Git core:** `merge` (preserves branch history) vs `rebase` (linear history — **never rebase shared `main` branches!**), `cherry-pick`, `git bisect` (binary search regression commit!), `git stash`, interactive squash before PR merge.
- **Maven (installed locally: 3.9.16):** `mvn clean verify` runs compile + unit + Failsafe integration tests; `pom.xml` uses BOM (`spring-boot-dependencies`), `dependency:tree` resolves version conflicts!
- **Gradle (reference only — not installed locally):** Kotlin DSL (`build.gradle.kts`), faster incremental build cache & task graph (`./gradlew check bootJar`).
""")

put("14-DevOps-Cloud/03-docker-and-kubernetes/README.md", """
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
""")

put("14-DevOps-Cloud/04-cicd-github-actions-jenkins/README.md", """
# CI/CD: GitHub Actions & Jenkins

![CI/CD GitHub Actions Pipeline](../../assets/devops/cicd-github-actions-pipeline.svg)

- **GitHub Actions:** YAML workflows under `.github/workflows/ci.yml` — run compile, unit tests, Testcontainers ITs, SonarQube/Trivy scans, Docker build, push to ECR/GHCR, deploy staging → smoke tests → manual/canary prod promotion.
- **Security rule:** Pin third-party actions by commit SHA, grant minimal `permissions: contents: read`, and use **OIDC federation** instead of static AWS access keys!
- **Jenkins:** Declarative `Jenkinsfile` (`agent`, `stages`, `post { always { ... } }`) common in self-hosted enterprises.
""")

put("14-DevOps-Cloud/05-aws-cloud-and-observability/README.md", """
# AWS Cloud, Observability & Terraform IaC

![AWS VPC Reference Architecture](../../assets/devops/aws-vpc-reference-arch.svg)

| Service | Engineering Role | Security / Cost Rule |
|---|---|---|
| **VPC** | Network isolation (public ALB vs private app vs isolated DB subnets) | Never put RDS on a public subnet! |
| **EC2 / ECS / EKS** | Compute hosting Docker containers | Right-size instances, autoscale on CPU/latency |
| **S3** | Angular static SPA, file uploads, DB backups, Terraform state | Block public access by default; use CloudFront OAC & pre-signed URLs |
| **RDS (PostgreSQL)** | Managed Multi-AZ backups, PITR, automated failover | Encrypt at rest (KMS), enforce SSL, IAM/Secrets Mgr creds |
| **IAM** | Identity & least-privilege permissions | Roles over long-lived IAM keys; **zero `*:*` policies!** |
| **ALB / CloudWatch** | TLS, L7 routing, logs, metrics, alarms, dashboards | Alert on **symptoms** (5xx, p95, DB pool), not noisy CPU blips |
| **Terraform (IaC)** | Versioned reproducible infra (`plan` in PR → `apply` on merge) | Remote S3 backend + DynamoDB state locking |
""")

put("14-DevOps-Cloud/06-hands-on-spring-angular-deployment.md", """
# Hands-On Deployment: Spring Boot + Angular Behind One Origin

![Spring Boot and Angular Unified Deployment](../../assets/devops/spring-angular-deploy-flow.svg)

## Production `nginx.conf` for Angular + `/api` Reverse Proxy
```nginx
server {
    listen 80;
    root /usr/share/nginx/html;
    index index.html;

    # Never cache index.html so users get new hashed JS bundles immediately!
    location = /index.html {
        add_header Cache-Control "no-cache, no-store, must-revalidate";
    }

    # Immutable cache for hashed Angular build assets
    location ~* \\.(js|css|png|svg|woff2)$ {
        add_header Cache-Control "public, max-age=31536000, immutable";
    }

    # Proxy API calls to Spring Boot container on Docker/K8s network
    location /api/ {
        proxy_pass http://backend:8080/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # SPA fallback so deep links like /employees/42 work on hard refresh!
    location / {
        try_files $uri $uri/ /index.html;
    }
}
```
*(Illustrative config — verify upstream hostnames, TLS termination, and security headers before public exposure.)*
""")

# ---------------- DOMAIN 15: APPLICATION SECURITY ----------------
put("15-Security/README.md", """
# Domain 15 — Application Security (Developer Perspective)

![Defense-in-Depth Against OWASP Top 10](../assets/security/defense-in-depth-owasp.svg)

## Navigation
- [01 — OWASP Top 10 Mapped to Java, Spring Boot & Angular](01-owasp-top-10-for-developers.md)
- [02 — AuthN/Z, Input Validation, Output Encoding, SQLi, XSS & CSRF](02-authn-authz-validation-encoding-injection.md)
- [03 — SSRF, Broken Access Control (IDOR), Misconfig, Data Exposure & Dependencies](03-ssrf-access-control-misconfig-deps.md)
- [04 — Cryptography, Password Hashing, Encryption, TLS & Secrets Management](04-cryptography-hashing-encryption-tls-secrets.md)
- [05 — API Security, Logging Security, Threat Modeling & Remediation](05-api-logging-threat-modeling-security-testing.md)
""")

put("15-Security/01-owasp-top-10-for-developers.md", """
# OWASP Top 10 Mapped to Java / Spring Boot / Angular

| OWASP Risk | Real Example in Our Stack | Primary Fix |
|---|---|---|
| **A01 Broken Access Control** | `GET /api/v1/payslips/99` returns colleague's salary (IDOR!) | Verify ownership/tenant inside SQL `WHERE` + `@PreAuthorize` |
| **A02 Cryptographic Failures** | Plain SHA-256 passwords, HTTP instead of HTTPS, PII unencrypted | BCrypt/Argon2id, TLS 1.3, KMS encryption at rest |
| **A03 Injection** | String-concatenated JPQL/SQL, dynamic `ORDER BY`, raw HTML | Bound params, allowlists, Angular escaping |
| **A04 Insecure Design** | No rate limit on OTP, client-trusted checkout price | Threat model early; recompute totals server-side! |
| **A05 Security Misconfig** | Public `/actuator/env`, wildcard CORS + creds, stack traces in JSON | Deny-by-default security chain, internal actuator port |
| **A06 Vulnerable Components** | Outdated Spring/Jackson/Log4j/npm packages | Dependabot, Trivy, OWASP Dependency-Check |
| **A07 Auth Failures** | Long-lived JWT in `localStorage`, missing brute-force limit | Short JWT in memory + HttpOnly refresh rotation + rate limit |
| **A08 Software/Data Integrity** | Unsafe Java deserialization (`ObjectInputStream`), unsigned webhooks | JSON/Protobuf + HMAC signature check + pinned CI actions |
| **A09 Logging & Monitoring Failures** | Logging JWTs/passwords, OR zero audit logs on admin deletes | Redact secrets + immutable audit log + alerting |
| **A10 SSRF** | Server fetches user-supplied URL (`http://169.254.169.254/...` AWS metadata!) | Strict domain allowlist, block private/link-local IPs, IMDSv2! |
""")

put("15-Security/02-authn-authz-validation-encoding-injection.md", """
# Input Validation, Output Encoding, SQLi, XSS & CSRF

- **Validate on server ALWAYS** (allowlist format, length, numeric bounds, enum values — client validation is UX only!).
- **SQL Injection:** Parameterized queries (`PreparedStatement` / JPA `:param`); allowlist dynamic sort columns (`Map.of("name", "fullName")`).
- **XSS:** Context-aware output encoding (Angular handles interpolation automatically); ship strict `Content-Security-Policy`; avoid `bypassSecurityTrust*`.
- **CSRF:** `SameSite=Lax/Strict` cookies + CSRF tokens on state-changing cookie-authenticated endpoints (including `/auth/refresh`!).
""")

put("15-Security/03-ssrf-access-control-misconfig-deps.md", """
# SSRF, Broken Access Control, Misconfiguration & Dependency Hygiene

- **SSRF Defense:** Resolve DNS, reject loopback (`127.0.0.0/8`), RFC1918 private ranges, and cloud metadata (`169.254.169.254`), disable HTTP redirects to internal hosts, and enforce **AWS IMDSv2**.
- **IDOR / Tenant Leak Defense:** Never rely on sequential integer IDs alone as "secrecy" — check `tenant_id` & owner explicitly in **every** endpoint + write negative integration tests!
- **Dependency Hygiene:** Lockfiles committed, automated CVE scanning in CI, rapid patching policy for Critical/High CVEs.
""")

put("15-Security/04-cryptography-hashing-encryption-tls-secrets.md", """
# Cryptography, Hashing, Encryption, TLS & Secrets

![OAuth 2.0 PKCE Sequence](../../assets/security/oauth2-pkce-sequence.svg)

- **Password Hashing (One-Way + Slow + Salted):** **Argon2id** (preferred) or **BCrypt (cost 10–12)**.
- **Message Integrity / Webhooks:** **HMAC-SHA256** verified with **constant-time comparison** (`MessageDigest.isEqual`) + timestamp replay window!
- **Encryption at Rest:** **AES-256-GCM** (authenticated encryption!) managed via KMS envelope encryption — never invent custom crypto or reuse IVs/nonces!
- **In Transit:** TLS 1.3 (or 1.2+ strong ciphers), HSTS, certificate auto-renewal.
- **Secrets:** Never commit `.env`, private keys, or credentials to Git. Use Vault / AWS Secrets Manager + rotation.
""")

put("15-Security/05-api-logging-threat-modeling-security-testing.md", """
# API Security, Logging Security, Threat Modeling & Testing

![Threat Modeling Trust Boundaries](../../assets/security/threat-model-trust-boundaries.svg)

- **Logging safety:** Redact `Authorization`, `Cookie`, passwords, OTPs, PANs/cards, and PII; neutralize CRLF (`\\r`, `\\n`) before plain-text logging (prefer JSON logging!).
- **Threat modeling (15 min per feature):** Draw data flow + trust boundaries → ask **STRIDE** at every boundary crossing → add explicit test for each high-risk threat!
- **Security testing:** Automated negative authorization tests (user A trying user B's ID → `403`/`404`!), SAST (SonarQube/Semgrep), SCA (Trivy/Dependabot), periodic DAST/pentest.
""")

# ---------------- DOMAIN 16: ENGINEERING PRACTICES ----------------
put("16-Engineering-Practices/README.md", """
# Domain 16 — Engineering Practices & SRE

## Navigation
- [01 — Clean Code, SOLID, DRY, KISS, YAGNI & Readability](01-clean-code-solid-dry-kiss-yagni.md)
- [02 — Code Reviews, Refactoring & Technical Debt](02-code-reviews-refactoring-tech-debt.md)
- [03 — Logging, Monitoring, Debugging, Profiling & Performance](03-logging-monitoring-debugging-profiling-perf.md)
- [04 — Docs, API Design, Error Handling, VCS & Release Management](04-docs-api-design-errors-vcs-releases.md)
- [05 — Production Support, Incidents, RCA & Reliability Engineering](05-production-support-rca-incidents-sre.md)
""")

put("16-Engineering-Practices/01-clean-code-solid-dry-kiss-yagni.md", """
# Clean Code, SOLID, DRY, KISS & YAGNI

- **KISS:** Choose the simplest solution meeting today's real invariants — clever one-liners lose to clear readable code at 2 AM!
- **YAGNI:** Do not build speculative plugin frameworks for hypothetical Year-3 features.
- **DRY (Balanced!):** Deduplicate **shared business rules**, *not* two DTOs that merely look similar today and will evolve differently tomorrow (*"duplication is cheaper than the wrong abstraction"*).
- **Readability habits:** Guard clauses (early returns, flat nesting), intention-revealing names, small cohesive methods, immutable data where practical, comments explaining ***why*** (not *what*).
""")

put("16-Engineering-Practices/02-code-reviews-refactoring-tech-debt.md", """
# Code Reviews, Safe Refactoring & Technical Debt

- **Safe Refactoring Loop:** Ensure characterization/regression tests are green → apply small mechanical steps (`extract method`, `rename`, `replace conditional with strategy`) → keep refactor PRs **separate** from behavior-change PRs!
- **Technical Debt Management:** Track shortcuts visibly (`TODO(debt): reason + revisit trigger`), tie remediation to concrete delivery/outage cost, and pay down steadily (~15–20% capacity).
- See full review checklist: [how-to-review-code.md](../question-skills/how-to-review-code.md).
""")

put("16-Engineering-Practices/03-logging-monitoring-debugging-profiling-perf.md", """
# Logging, Monitoring, Debugging, Profiling & Performance

- **Golden order of performance work:** **Measure → Find widest bottleneck → Fix algorithm / SQL / N+1 / I/O → Re-measure!**
- **Logging levels:** `ERROR` (actionable failure needing attention), `WARN` (degraded/retried/suspicious), `INFO` (key business state transitions), `DEBUG` (verbose local diagnostics).
- **Profiling tools:** JFR + async-profiler flame graphs (Java CPU/allocations), Eclipse MAT (heap dumps), `EXPLAIN (ANALYZE, BUFFERS)` (PostgreSQL), Chrome DevTools Performance/Network (Angular).
""")

put("16-Engineering-Practices/04-docs-api-design-errors-vcs-releases.md", """
# Docs, API Design, Error Handling, VCS & Release Management

- **REST API Craft:** Plural nouns (`/employees`), proper HTTP verbs & idempotency (`GET`/`PUT`/`DELETE` idempotent; `POST` needs `Idempotency-Key` when retryable!), consistent `ProblemDetail` errors, bounded pagination, UTC ISO-8601 timestamps, integer minor-unit/string-decimal money.
- **Release safety:** Semantic/dated release tags, **Expand-and-Contract** DB migrations, feature flags decoupling *deploy* from *release*, automated rollback trigger if 5xx/p95 breaches SLO.
""")

put("16-Engineering-Practices/05-production-support-rca-incidents-sre.md", """
# Production Support, Incidents, RCA & Reliability Engineering

- **SLI → SLO → Error Budget:** Tie alert urgency to **user-facing burn rate** so on-call engineers sleep well and fix real risks instead of muting noisy alerts!
- **Incident Flow:** Mitigate fast (rollback/flag) → preserve forensic evidence (logs/thread dump/DB stats) → communicate clearly → run **blameless RCA** with dated systemic action items.
- **Runbooks:** Keep concise step-by-step recovery commands beside every critical alert.
- See also Domain 00: [Production Debugging & RCA](../00-Career-Preparation/06-production-debugging-incidents-rca-tech-debt.md).
""")

# ---------------- DEBUGGING PRACTICE + SOLUTION ----------------
put("coding-practice/debugging/01-five-production-bugs.md", """
# Problem DBG-01: Five Real Production Bugs (Java, SQL, Spring, Security & Angular)

- **Difficulty:** Real-World / SDE-2 Debugging Interview
- **Instructions:** For each snippet below, identify **(a) the exact bug**, **(b) the production failure**, and **(c) the clean fix + guardrail test** — *before* opening the solution!

1. **Java:** `Map<Integer, String>` with key `BigDecimal("1.0")` lookup using `new BigDecimal("1.00")` returns `null`.
2. **SQL (PG):** `SELECT id FROM users WHERE id NOT IN (SELECT owner_id FROM tasks);` returns **0 rows** when one task has `owner_id = NULL`.
3. **Spring:** `@Service` calls `this.saveAuditLog()` annotated `@Transactional(REQUIRES_NEW)` inside a failing `@Transactional` method — audit row vanishes!
4. **Security:** `GET /api/v1/invoices/{id}` checks `@PreAuthorize("hasRole('USER')")` — any logged-in user can read every other customer's invoice by incrementing `id`!
5. **Angular:** Component uses `ChangeDetectionStrategy.OnPush`; after `this.items.push(created)`, the list on screen refuses to update!

---
> When done diagnosing independently: [Solution DBG-01](../solutions/debugging/01-five-production-bugs-solution.md)
""")

put("coding-practice/solutions/debugging/01-five-production-bugs-solution.md", """
# Solution DBG-01: Five Real Production Bugs

- **Problem:** [01-five-production-bugs.md](../../debugging/01-five-production-bugs.md)

1. **`BigDecimal` in `HashMap`:** `BigDecimal.equals()` & `hashCode()` include **scale** (`1.0 != 1.00`!). *Fix:* normalize with `.stripTrailingZeros()` or fixed scale (or use `long` minor units!).
2. **SQL `NOT IN` + `NULL`:** Three-valued SQL logic makes `x NOT IN (1, NULL)` evaluate to `UNKNOWN` for every row! *Fix:* always use **`NOT EXISTS`**.
3. **Spring `@Transactional` self-invocation:** Calling `this.saveAuditLog()` bypasses the CGLIB proxy completely. *Fix:* extract into a separate `AuditLogService` bean (or use an outbox).
4. **Broken Object-Level Auth (IDOR):** Role check alone doesn't verify ownership! *Fix:* scope query `WHERE id = :id AND owner_id = :currentUserId` (and tenant ID!) + add negative integration test returning `403`/`404`.
5. **Angular `OnPush` mutation:** `push()` mutates the array in place keeping the exact same object reference, so `OnPush` skips checking. *Fix:* immutable update `this.items.update(list => [...list, created])` (Signals!).
""")

print("Batch 11 written cleanly (Domains 13-16 + DBG-01).")
