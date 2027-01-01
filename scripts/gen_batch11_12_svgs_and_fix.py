"""Restore missing pattern docs (03/04) and generate 20 SVGs for Batches 11 & 12."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from svg_builder import SvgCanvas

REPO = ROOT / "Java-Full-Stack-Product-Engineering"
ASSETS = REPO / "assets"

# Ensure 03-behavioral and 04-enterprise-and-architecture exist in REPO
(REPO / "10-Software-Design-Patterns" / "03-behavioral").mkdir(parents=True, exist_ok=True)
(REPO / "10-Software-Design-Patterns" / "03-behavioral" / "README.md").write_text("""# Behavioral Patterns (9/9)

| Pattern | Problem Solved | Java / Spring Real-World Use |
|---|---|---|
| **Strategy** | Swap algorithms cleanly at runtime without `if/else` chains | `Comparator`, `PricingStrategy`, `PasswordEncoder`, Spring `List<Handler>` |
| **Observer** | Notify multiple subscribers when state changes (pub-sub) | **Spring `ApplicationEventPublisher` / `@EventListener`**, **RxJS `Observable`**, Angular Signals |
| **Command** | Encapsulate request as an object (queue, undo/redo, audit) | `Runnable`/`Callable`, job queues, undo stack |
| **Template Method** | Fix skeleton algorithm; subclasses customize specific steps | **`JdbcTemplate`**, `RestTemplate`, `AbstractList`, `OncePerRequestFilter` |
| **State** | Replace giant status `switch` blocks with state objects | `OrderState`, `PaymentState`, Circuit Breaker (`CLOSED`/`OPEN`/`HALF_OPEN`) |
| **Chain of Responsibility** | Pass request through ordered handlers that process/short-circuit | **`SecurityFilterChain`**, Servlet `FilterChain`, logging pipeline |
| **Iterator** | Traverse aggregate sequentially without exposing internals | `java.util.Iterator`, `ListIterator`, `Stream` |
| **Mediator** | Centralize many-to-many object interaction | Spring `DispatcherServlet`, air-traffic controller / chat room hub |
| **Visitor** | Add new operations over stable element hierarchies | AST compilers, file-tree scanners (`Files.walkFileTree` `FileVisitor`) |

```java
public interface DiscountStrategy {
    String tier();
    long applyDiscount(long cents);
}

final class RegularDiscount implements DiscountStrategy {
    public String tier() { return "REGULAR"; }
    public long applyDiscount(long cents) { return cents; }
}

final class VipDiscount implements DiscountStrategy {
    public String tier() { return "VIP"; }
    public long applyDiscount(long cents) { return Math.round(cents * 0.85); }
}
```
> **Interview insight:** **Strategy** swaps *how* a task runs; **State** changes behavior as lifecycle transitions; **Template Method** fixes the skeleton via inheritance (prefer Strategy composition!).
""", encoding="utf-8")

(REPO / "10-Software-Design-Patterns" / "04-enterprise-and-architecture").mkdir(parents=True, exist_ok=True)
(REPO / "10-Software-Design-Patterns" / "04-enterprise-and-architecture" / "README.md").write_text("""# Enterprise & Architectural Patterns (10/10)

![Hexagonal / Clean Architecture](../../assets/patterns/hexagonal-clean-architecture.svg)

| Pattern | Core Idea | Spring / Full-Stack Use | Watch Out For |
|---|---|---|---|
| **Dependency Injection (DI)** | Supply collaborators externally (constructor!) | Spring IoC container, Angular `inject()` | Hidden field injection |
| **Repository** | Collection-like abstraction over persistence | `JpaRepository`, port interfaces | Leaking JPA quirks into domain |
| **Unit of Work** | Track changes and commit atomically together | **Hibernate Persistence Context** + `@Transactional` | Long-running open sessions |
| **Specification** | Composable reusable query predicates | Spring Data `Specification<T>` | Dynamic criteria readability |
| **DTO** | Separate wire/API contract from DB entity | Java `record` DTOs + TS interfaces | Accidental 1:1 boilerplate churn |
| **MVC** | Separate Model, View, Controller | Spring Web MVC (`DispatcherServlet`) | Bloated "Fat Controllers" |
| **Layered Architecture** | Controller → Service → Repository → DB | Classic Spring Boot structure | Anemic domain + DB-driven design |
| **Hexagonal (Ports & Adapters)** | Pure domain core behind port interfaces; adapters on edge | High-value core services (Payments, Banking) | Overkill for tiny throwaway CRUD |
| **Clean Architecture** | Concentric inward dependency rule | Enterprise long-lived systems | Mapping overhead if dogmatic |
| **Domain-Driven Design (DDD)** | Bounded contexts, aggregates, entities, value objects, domain events | Microservices & complex business rules | Wrong aggregate size (contention!) |

> **Pragmatic SDE-2 advice:** Simple CRUD → **Clean Layered Architecture** with DTOs + `@Service` + `JpaRepository`. Complex money/booking domain → **Hexagonal / DDD** with pure domain tests running in milliseconds.
""", encoding="utf-8")

# Batch 11: DevOps (5) + Security (3)
DEV = ASSETS / "devops"
SEC = ASSETS / "security"
PRJ = ASSETS / "projects"

def make_devops_svgs() -> None:
    c = SvgCanvas(1020, 320, "Docker Compose Full-Stack Network", "Angular Nginx container, Spring Boot container, PostgreSQL with named volume, and Redis on isolated Docker bridge network.")
    c.header("Local Full-Stack Docker Compose Topology", "Isolated bridge network (`app-net`) · Service DNS names (`postgres`, `redis`, `backend`) · Persistent named volume", y=34)
    c.panel(36, 76, 948, 194, "Docker Bridge Network: app-net", fill="#F8FAFC", stroke="#64748B", dashed=True)
    c.box(64, 128, 190, 78, "frontend (Nginx)", ["Angular static build", "Port 4200 → 80"], tone="purple")
    c.box(318, 128, 210, 78, "backend (Spring Boot)", ["JRE 21 Alpine non-root", "Port 8080"], tone="green")
    c.database(594, 118, 165, 94, "postgres:16", "pg_data volume", tone="teal")
    c.database(804, 118, 150, 94, "redis:7", "cache / RL", tone="red")
    c.arrow(254, 167, 318, 167, label="/api proxy", label_dy=-8)
    c.arrow(528, 154, 594, 154)
    c.arrow(528, 182, 804, 182, dashed=True)
    c.footer("Use depends_on with condition: service_healthy + healthchecks so Spring Boot waits until PostgreSQL actually accepts queries!")
    c.save(DEV / "docker-compose-fullstack.svg")

    c = SvgCanvas(1020, 330, "Kubernetes Cluster Core Objects", "Traffic enters Ingress -> Service (ClusterIP) -> Deployment-managed Pods reading ConfigMaps and Secrets with HPA autoscaling.")
    c.header("Kubernetes Core Objects — Spring Boot & Angular", "Deployment guarantees replicas · Readiness probe controls Service endpoints · ConfigMaps/Secrets decouple config", y=34)
    c.box(36, 134, 145, 62, "Ingress / ALB", ["TLS + Path Route"], tone="amber")
    c.box(236, 134, 160, 62, "Service (ClusterIP)", ["Stable DNS + LB"], tone="blue")
    c.panel(452, 78, 300, 178, "Deployment (HPA 2..10 Pods)", fill="#F0FDF4", stroke="#16A34A")
    c.box(476, 114, 115, 52, "Pod 1", ["app + probes"], tone="green", shadow=False)
    c.box(612, 114, 115, 52, "Pod 2", ["app + probes"], tone="green", shadow=False)
    c.box(476, 182, 251, 48, "Resource req/limits + SIGTERM", [], tone="teal", title_size=10, shadow=False)
    c.box(804, 96, 178, 52, "ConfigMap", ["non-secret YAML"], tone="slate")
    c.box(804, 168, 178, 52, "Secret / Vault", ["DB_PASS · JWT_KEY"], tone="red")
    c.arrow(181, 165, 236, 165)
    c.arrow(396, 165, 452, 165)
    c.arrow(804, 122, 752, 140, dashed=True)
    c.arrow(804, 194, 752, 178, dashed=True)
    c.footer("Liveness checks JVM health (never external DB!); Readiness checks DB so failing pods drain traffic without restart storms.")
    c.save(DEV / "kubernetes-deployment-flow.svg")

    c = SvgCanvas(1040, 300, "CI/CD Pipeline (GitHub Actions)", "PR commit triggers lint, unit/integration tests, security/SAST scan, Docker image build/push, staging deploy with smoke tests, and guarded prod rollout.")
    c.header("Production CI/CD Pipeline (GitHub Actions)", "Fail fast on cheap checks (compile/lint/test) before building images or touching production", y=34)
    stages = [("1. Checkout", "SHA pin", "slate"), ("2. Test", "JUnit+Testcont.", "blue"), ("3. SAST/SCA", "Sonar+Trivy", "red"),
              ("4. Build Image", "multi-stage", "amber"), ("5. Staging", "smoke + E2E", "teal"), ("6. Prod", "canary/blue-green", "green")]
    for i, (t, s, tone) in enumerate(stages):
        x = 28 + i * 166
        c.box(x, 114, 146, 68, t, [s], tone=tone, title_size=11, line_size=9.5, shadow=False)
        if i < 5:
            c.arrow(x + 146, 148, x + 166, 148)
    c.footer("Never store cloud static keys in GitHub Secrets long-term — prefer OIDC federation to AWS IAM short-lived roles!")
    c.save(DEV / "cicd-github-actions-pipeline.svg")

    c = SvgCanvas(1020, 350, "AWS VPC Reference Architecture", "Public subnet holds ALB/NAT; private app subnet runs ECS/EKS Spring Boot; isolated private data subnet runs RDS PostgreSQL Multi-AZ; S3+CloudFront serve Angular.")
    c.header("AWS Reference Architecture (Least-Privilege VPC)", "Databases & app pods stay in PRIVATE subnets with zero public IPs", y=34)
    c.box(30, 126, 155, 76, "CloudFront + S3", ["Angular SPA", "TLS + Edge Cache"], tone="purple")
    c.panel(220, 74, 590, 214, "AWS VPC (Multi-AZ)", fill="#F8FAFC", stroke="#64748B")
    c.panel(238, 106, 160, 160, "Public Subnet", fill="#FEF3C7", stroke="#D97706", dashed=True)
    c.box(252, 146, 132, 68, "ALB + WAF", ["HTTPS 443"], tone="amber", shadow=False)
    c.panel(418, 106, 180, 160, "Private App", fill="#F0FDF4", stroke="#16A34A", dashed=True)
    c.box(432, 146, 152, 68, "ECS / EKS Pods", ["Spring Boot 21"], tone="green", shadow=False)
    c.panel(618, 106, 174, 160, "Private Data", fill="#CCFBF1", stroke="#0D9488", dashed=True)
    c.database(634, 142, 142, 74, "RDS PG", "Multi-AZ", tone="teal")
    c.box(846, 126, 144, 76, "CloudWatch +", ["Secrets Mgr", "IAM Roles"], tone="red")
    c.arrow(185, 164, 252, 180)
    c.arrow(384, 180, 432, 180)
    c.arrow(584, 180, 634, 180)
    c.arrow(846, 164, 792, 164, dashed=True)
    c.footer("Managed with Terraform IaC (remote state in S3 + DynamoDB lock) for reproducible Dev / Staging / Prod environments.")
    c.save(DEV / "aws-vpc-reference-arch.svg")

    c = SvgCanvas(980, 290, "Spring Boot and Angular Build & Deploy Flow", "Single-origin Nginx or CloudFront routing static SPA assets and /api traffic to Spring Boot containers.")
    c.header("Spring Boot + Angular Unified Deployment Flow", "Zero CORS issues in prod when routed behind one domain (`app.company.com` + `/api/*`)", y=34)
    c.box(38, 112, 180, 64, "ng build (prod)", ["dist/browser/*.js"], tone="purple")
    c.box(278, 112, 180, 64, "mvn package", ["app.jar → JRE 21"], tone="green")
    c.box(518, 112, 200, 64, "Nginx / CloudFront", ["/ → SPA · /api → Boot"], tone="amber")
    c.box(778, 112, 166, 64, "Flyway + PG", ["Expand-Contract"], tone="teal")
    c.arrow(218, 144, 518, 144, dashed=True)
    c.arrow(458, 144, 518, 144)
    c.arrow(718, 144, 778, 144)
    c.footer("Always serve `index.html` with `Cache-Control: no-cache` and hashed JS/CSS chunks with `immutable, max-age=31536000`.")
    c.save(DEV / "spring-angular-deploy-flow.svg")

def make_security_svgs() -> None:
    c = SvgCanvas(1020, 350, "OAuth 2.0 Authorization Code Flow with PKCE", "SPA generates code_verifier and SHA-256 code_challenge, redirects user to Auth Server, exchanges auth code + verifier for tokens.")
    c.header("OAuth 2.0 Authorization Code + PKCE (Angular SPA)", "Replaces deprecated Implicit Flow — prevents stolen authorization code replay!", y=34)
    lanes = [(140, "Angular SPA", "purple"), (510, "Auth Server / IdP", "red"), (880, "Spring Resource Svc", "green")]
    for lx, lbl, tone in lanes:
        c.box(lx - 90, 72, 180, 38, lbl, [], tone=tone, title_size=11)
        c.raw(f'<line x1="{lx}" y1="110" x2="{lx}" y2="306" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 4"/>')
    c.arrow(140, 140, 510, 140, label="1. /authorize + code_challenge (S256)", label_dy=-8, color="#2563EB", marker="arrow-blue")
    c.arrow(510, 178, 140, 178, label="2. redirect with one-time auth_code", label_dy=-8, dashed=True)
    c.arrow(140, 216, 510, 216, label="3. /token + auth_code + code_verifier", label_dy=-8, color="#D97706", marker="arrow-amber")
    c.arrow(510, 252, 140, 252, label="4. id_token + short-lived access_token", label_dy=-8, color="#16A34A", marker="arrow-green")
    c.arrow(140, 286, 880, 286, label="5. API call Bearer token → verified via JWKS public key", label_dy=-8, color="#7C3AED")
    c.footer("Prefer proven IdPs (Keycloak, Auth0, Cognito, Okta) rather than hand-rolling OAuth 2.0 Authorization Servers.")
    c.save(SEC / "oauth2-pkce-sequence.svg")

    c = SvgCanvas(1020, 310, "OWASP Top Defense Layers", "Defense-in-depth showing WAF/TLS, AuthN/Z + IDOR checks, Validation/Parameterized SQL, Output Encoding/CSP, and Secrets/Audit.")
    c.header("Defense-in-Depth Against OWASP Top 10", "Never rely on one control — layer independent barriers across browser, edge, app, and DB", y=34)
    layers = [("Edge / TLS", "HSTS · WAF · RL", "amber"), ("AuthN / AuthZ", "JWT · RBAC · IDOR", "red"),
              ("Input / SQL", "DTO · Param SQL", "blue"), ("Output / DOM", "CSP · Escape XSS", "purple"), ("Data / Audit", "BCrypt · KMS · Log", "teal")]
    for i, (t, s, tone) in enumerate(layers):
        x = 34 + i * 194
        c.box(x, 118, 172, 74, t, [s], tone=tone, title_size=11.5, line_size=9.5, shadow=False)
        if i < 4:
            c.arrow(x + 172, 155, x + 194, 155)
    c.footer("Broken Access Control (A01) — especially IDOR and missing tenant filters — remains the #1 real-world web API vulnerability.")
    c.save(SEC / "defense-in-depth-owasp.svg")

    c = SvgCanvas(980, 310, "Threat Modeling Trust Boundaries", "Shows untrusted Internet zone crossing edge boundary into DMZ/Gateway, internal app zone, and strictly protected data/secrets zone.")
    c.header("Threat Modeling — Trust Boundaries (STRIDE)", "Validate, authenticate, authorize, and rate-limit at EVERY boundary crossing", y=34)
    c.panel(30, 80, 210, 174, "Untrusted (Internet)", fill="#FEF2F2", stroke="#DC2626", dashed=True)
    c.box(52, 134, 166, 62, "Users / Bots", ["Spoofing · Injection"], tone="red", shadow=False)
    c.panel(276, 80, 220, 174, "Edge / DMZ", fill="#FEF3C7", stroke="#D97706", dashed=True)
    c.box(298, 134, 176, 62, "Gateway / WAF", ["TLS · RL · CORS"], tone="amber", shadow=False)
    c.panel(532, 80, 210, 174, "App Zone", fill="#EFF6FF", stroke="#2563EB", dashed=True)
    c.box(554, 134, 166, 62, "Spring Boot", ["RBAC · IDOR · Logs"], tone="blue", shadow=False)
    c.panel(778, 80, 172, 174, "Data Zone", fill="#CCFBF1", stroke="#0D9488", dashed=True)
    c.database(798, 130, 132, 74, "PG + KMS", "Enc at rest", tone="teal")
    c.arrow(218, 165, 298, 165)
    c.arrow(474, 165, 554, 165)
    c.arrow(720, 165, 798, 165)
    c.footer("STRIDE: Spoofing · Tampering · Repudiation · Information Disclosure · Denial of Service · Elevation of Privilege.")
    c.save(SEC / "threat-model-trust-boundaries.svg")

def make_project_svgs() -> None:
    projects = [
        ("p1-employee", "Project 1 — Employee Management",
         [("Angular 19 UI", "Signals + Guards", "purple"), ("Spring Security", "JWT + RBAC", "red"), ("Employee API", "Boot + JPA DTO", "blue"), ("PostgreSQL 16", "Indexes + Audit", "teal")],
         [("departments", [("PK","id","BIGINT"),("UQ","code","VARCHAR")]), ("employees", [("PK","id","BIGINT"),("FK","dept_id","BIGINT"),("UQ","email","TEXT"),("","version","BIGINT")]), ("audit_logs", [("PK","id","BIGINT"),("","actor_id","BIGINT"),("","action","TEXT")])]),
        ("p2-banking", "Project 2 — Secure Banking",
         [("Angular UI", "2FA + Transfer", "purple"), ("Auth + RBAC", "Idempotency-Key", "red"), ("Transfer Svc", "Lock Ordering", "blue"), ("PG Ledger", "Double-Entry ACID", "teal")],
         [("accounts", [("PK","id","BIGINT"),("","balance_c","BIGINT"),("","version","BIGINT")]), ("ledger_entries", [("PK","id","BIGINT"),("FK","account_id","BIGINT"),("","txn_id","UUID"),("","amount_c","BIGINT")]), ("idempotency", [("PK","key","TEXT"),("","hash","TEXT")])]),
        ("p3-ecommerce", "Project 3 — Full-Stack E-Commerce",
         [("Angular Store", "Catalog + Cart", "purple"), ("Spring Boot API", "JWT + Admin", "blue"), ("Order/Inv Svc", "Atomic Reserve", "green"), ("PG + Redis", "ACID + Cart", "teal")],
         [("products", [("PK","id","BIGINT"),("UQ","sku","TEXT"),("","price_c","BIGINT")]), ("orders", [("PK","id","BIGINT"),("FK","user_id","BIGINT"),("","state","TEXT")]), ("order_items", [("PK","id","BIGINT"),("FK","order_id","BIGINT"),("","unit_price_c","BIGINT")])]),
        ("p4-microservices-order", "Project 4 — Microservices Order Mgmt",
         [("API Gateway", "TLS + JWT + RL", "amber"), ("Order + Inv + Pay", "Saga + Outbox", "blue"), ("Kafka (KRaft)", "Event Backbone", "green"), ("PG + Redis", "DB-per-Service", "teal")],
         [("orders_db", [("PK","order_id","UUID"),("","status","TEXT")]), ("outbox_events", [("PK","event_id","UUID"),("","payload","JSONB"),("","sent_at","TS")]), ("processed_events", [("PK","event_id","UUID"),("","done_at","TS")])]),
        ("p5-distributed-payments", "Project 5 — Distributed Payments",
         [("Payment API", "Idempotency-Key", "red"), ("State Machine", "Init→Auth→Capt", "blue"), ("Outbox + Kafka", "Retries + DLT", "amber"), ("PSP + Recon", "PG Ledger ACID", "teal")],
         [("payments", [("PK","id","UUID"),("UQ","idemp_key","TEXT"),("","state","TEXT")]), ("attempts", [("PK","id","BIGINT"),("FK","payment_id","UUID"),("","psp_ref","TEXT")]), ("recon_diffs", [("PK","id","BIGINT"),("","status","TEXT")])]),
        ("p6-multi-tenant-saas", "Project 6 — Multi-Tenant SaaS",
         [("Angular SaaS", "Tenant Context", "purple"), ("Tenant Filter", "JWT tenant_id", "red"), ("Core + Billing", "Usage Metering", "blue"), ("PG (RLS + Disc.)", "Strict Isolation", "teal")],
         [("tenants", [("PK","tenant_id","UUID"),("","plan","TEXT")]), ("users", [("PK","user_id","UUID"),("FK","tenant_id","UUID"),("UQ","email","TEXT")]), ("usage_events", [("PK","id","BIGINT"),("FK","tenant_id","UUID"),("","units","INT")])]),
    ]
    for slug, title, boxes, tables in projects:
        # Architecture SVG
        c = SvgCanvas(1020, 290, f"{title} — Architecture", f"High-level component architecture for {title}")
        c.header(f"{title} — Architecture", "End-to-end production-style boundary flow", y=34)
        for i, (bt, bs, tone) in enumerate(boxes):
            x = 46 + i * 240
            c.box(x, 110, 200, 74, bt, [bs], tone=tone, title_size=12, line_size=10, shadow=False)
            if i < 3:
                c.arrow(x + 200, 147, x + 240, 147)
        c.footer(f"Domain 17 · {title} · Verified SVG Architecture")
        c.save(PRJ / f"{slug}-arch.svg")

        # ER Diagram SVG
        e = SvgCanvas(1020, 300, f"{title} — ER Diagram", f"Core database schema relationships for {title}")
        e.header(f"{title} — Core ER Schema (PostgreSQL 16)", "Primary keys, foreign keys, unique guards & concurrency/audit columns", y=34)
        for i, (tname, cols) in enumerate(tables):
            x = 46 + i * 320
            e.er_table(x, 96, 270, tname, cols, tone="teal" if i == 0 else ("blue" if i == 1 else "amber"))
            if i < len(tables) - 1:
                e.arrow(x + 270, 148, x + 320, 148, label="1:N", label_dy=-8)
        e.footer(f"Domain 17 · {title} · Verified SVG ER Diagram")
        e.save(PRJ / f"{slug}-er.svg")

make_devops_svgs()
make_security_svgs()
make_project_svgs()
print("Restored 2 pattern docs and generated 20 SVGs (DevOps + Security + 6 Projects x 2).")
