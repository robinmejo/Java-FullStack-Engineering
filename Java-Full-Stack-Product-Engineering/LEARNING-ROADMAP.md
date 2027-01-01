# Learning Roadmap & Prerequisite Graph

> Designed for an engineer with **~5 years of IT experience** targeting **SDE-2 roles at product-based companies**. Every stage builds directly on the previous stage — **do not skip fundamentals just because you have used a framework at work.**

---

## Prerequisite Order (6 Phases)

| Phase | Domains | Core Goal | Exit Signal (Self-Check) |
|---|---|---|---|
| **Phase 1: Foundations & Mindset** | `00`, `question-skills`, `01` (Core Java A–E) | Think like an owner; clarify requirements cleanly; master Java types, OOP, SOLID, Collections, Modern Java, Exceptions | Can implement `equals`/`hashCode` properly, explain `HashMap` resizing/treeification, and write clean Stream pipelines without side effects |
| **Phase 2: Internals, Problem-Solving & Data** | `01` (JVM, Concurrency, H), `02` (DSA), `03` (DB & SQL) | Master runtime behavior, algorithmic thinking, and relational modeling/query optimization | Can solve medium DSA problems independently in Java with dry runs & complexity; can explain PostgreSQL MVCC, composite indexes, and window functions |
| **Phase 3: Backend & Security Mastery** | `04` (Spring), `05` (Boot, JPA, Tx), `06` (Security), `10` (Patterns) | Understand framework internals, proxies, transactions, ORM pitfalls, and secure auth flows | Can trace a request through Security Filter Chain → Controller → Service (`@Transactional`) → Hibernate → PostgreSQL and fix N+1 or self-invocation bugs |
| **Phase 4: Full-Stack & Frontend Depth** | `08` (Angular & TS), `09` (Full-Stack), Project 1 & 2 | Build cohesive, type-safe, reactive Angular UIs integrated cleanly with secured Spring Boot APIs | Can build standalone Angular apps using Signals + RxJS + Reactive Forms + HTTP Interceptors + Route Guards and debug CORS/JWT refresh flows |
| **Phase 5: Distributed Systems, Design & Scale** | `07` (Microservices), `11` (LLD), `12` (HLD), Projects 3–6 | Design extensible OO systems and fault-tolerant distributed architectures with clear trade-offs | Can produce clean UML/LLD Java code under 60 min (with concurrency safety) and defend HLD capacity, DB sharding, Saga/Outbox, and failure modes |
| **Phase 6: Production Readiness & Interviews** | `13` (Testing), `14` (DevOps/Cloud), `15` (Security), `16` (Practices), `18` (Interviews), `19` (Revision) | Ship, test, secure, observe, debug, and articulate engineering decisions like an SDE-2 | Can write JUnit 5/Testcontainers/Angular tests, containerize & deploy via CI/CD, perform RCA from logs, and pass mock SDE-2 coding/LLD/HLD/behavioral rounds |

---

## Weekly Cadence (Sustainable Alongside a Full-Time Job)

| Day | Focus (60–120 min) | Output |
|---|---|---|
| **Mon** | Core concept deep dive (Java / Spring / DB / Microservices / Angular) | Notes in own words + 1 runnable code snippet |
| **Tue** | DSA pattern study + 1–2 problems (no solution peeking) | Logged in [DAILY-PRACTICE-TRACKER.md](coding-practice/DAILY-PRACTICE-TRACKER.md) |
| **Wed** | SQL / DB internals or Backend/Angular implementation | Schema + query + verified result table (or working feature) |
| **Thu** | DSA timed practice (1 medium, 40 min) + review | Edge cases + brute-force → optimized narration |
| **Fri** | LLD or HLD case study (draw architecture, write key interfaces) | 1 class/architecture sketch + trade-offs list |
| **Sat** | Real-world project build + Testing + Docker/CI-CD | Incremental vertical slice with tests |
| **Sun** | Spaced revision (`19-Revision/`), debugging/RCA drill, weekly tracker audit | Weak-area list for next week |

---

## Integrated Vertical Thread: Employee Management → Banking → E-Commerce → Microservices → Payments → SaaS

Instead of learning tools in isolated silos, follow the **same core domain entities** across layers:

1. **Employee Management (P1):** Java OOP → JPA entity → PostgreSQL schema → SQL queries → Spring Data repo → Service + `@Transactional` → REST Controller + DTO/Validation → Spring Security JWT/RBAC → Angular standalone component/service/interceptor → HTTP JSON contract → JUnit 5/Mockito/MockMvc/Testcontainers → Docker → CI/CD deployment.
2. **Secure Banking (P2):** Elevates concurrency, pessimistic/optimistic locking, ledger immutability, double-entry accounting, and financial auditability.
3. **E-Commerce (P3):** Adds catalog search, cart/checkout state machines, inventory reservation, and admin RBAC.
4. **Microservices Order Management (P4):** Decomposes the monolith with API Gateway, Kafka, Redis, Saga, Outbox, circuit breakers, and distributed tracing.
5. **Distributed Payment Processing (P5):** Deepens idempotency keys, webhook deduplication, state transitions, retries, DLQs, and reconciliation.
6. **Multi-Tenant SaaS (P6):** Introduces tenant isolation, RLS/discriminator/schema tradeoffs, usage metering, subscription billing, and multi-tenant observability.

---

## High-Yield Rules
- **Never skip the problem-solving phase:** Spend at least 20–30 minutes wrestling with a DSA or coding problem before opening a hint, and open `coding-practice/solutions/` only after writing an attempt.
- **Always connect theory to a real failure:** After learning a feature (`@Transactional`, `HashMap`, Kafka offsets, Angular `OnPush`), ask *"How does this break in production at 2 AM, and how would I prove it from logs/metrics?"*
- **Keep a living gap log:** Update [GAP-ANALYSIS.md](GAP-ANALYSIS.md) whenever a mock question or debugging exercise exposes a shallow mental model.
