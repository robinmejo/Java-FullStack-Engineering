# Gap Analysis — 5 YoE IT Exposure → SDE-2 Product Engineering

> **Core rule:** *Professional exposure ≠ mastery.* At ~5 years of experience, the biggest interview and on-the-job trap is relying on framework muscle memory ("I put `@Transactional` and it works") without understanding internals, failure modes, trade-offs, and algorithmic rigor.

---

## Exposure vs. SDE-2 Mastery Matrix

| Area | Typical 5-YoE Exposure | Required SDE-2 Product-Company Bar | How This Repo Closes the Gap |
|---|---|---|---|
| **Core Java & JVM** | Writes Spring services, Streams, `Optional`, basic OOP | Explains `HashMap` bucket/treeify internals, JMM happens-before, lock contention, G1GC pauses, heap dumps, memory leaks, Virtual Threads vs. platform threads | Batch 2 (`01-Core-Java/`), JVM/Memory SVGs, `coding-practice/concurrency/` |
| **DSA & Machine Coding** | Rarely writes trees/graphs/DP daily; rusty on Big O proofs | Recognizes patterns fast, clarifies constraints, ships bug-free Java code with edge cases & dry runs in 30–40 min, passes 60–90 min machine coding | Batch 3 (`02-DSA/`), 14-step pattern guide, `coding-practice/machine-coding/` |
| **SQL & Database Internals** | Writes CRUD queries and basic joins via JPA | Designs normalized schemas, writes window functions/CTEs, reads `EXPLAIN ANALYZE`, picks composite index column order, explains MVCC, deadlocks, isolation anomalies, sharding | Batch 4 (`03-Database-Engineering/`), 9-part PG/MySQL guides, `coding-practice/sql/` |
| **Spring & JPA/Hibernate** | Uses annotations (`@Service`, `@Autowired`, `@Transactional`) | Understands proxy creation, bean lifecycle, auto-config conditions, persistence context, dirty checking, N+1 fixes, propagation & self-invocation traps, connection pool sizing | Batch 5 (`04-Spring-Framework/`, `05-Spring-Boot/`), full request-flow SVGs |
| **Spring Security** | Copies JWT filter snippets; wires basic RBAC | Draws entire `SecurityFilterChain`, designs access+refresh rotation & revocation, OAuth2/PKCE, prevents IDOR/CSRF/XSS/CORS misconfig, protects secrets | Batch 6 (`06-Spring-Security/`), working JWT+RBAC code & sequence SVGs |
| **Angular & TypeScript** | Maintains existing screens, services, and forms | Designs standalone component architecture, strict TS narrowing/generics, RxJS leak-free streams (`switchMap`/`takeUntilDestroyed`), Signals, `OnPush`/Zoneless, interceptors, guards, unit tests | Batch 7 (`08-Angular/`, `09-Full-Stack-Architecture/`), real `.ts/.html/.css` specs |
| **Microservices & Kafka** | Calls REST APIs between services; basic queue usage | Designs bounded contexts, idempotent consumers, transactional outbox, Saga compensation, partition key strategy, circuit breakers/bulkheads, distributed tracing | Batch 8 (`07-Microservices/`), failure/recovery playbooks & SVGs |
| **LLD & Design Patterns** | Knows Singleton/Factory names vaguely | Translates ambiguous prompts into clean extensible entities, SOLID boundaries, justified patterns, concurrency-safe code, and testable modules | Batch 9 (`10-Software-Design-Patterns/`, `11-LLD/` — 12 full systems) |
| **HLD / System Design** | Familiar with deployed architecture diagram | Drives requirements, back-of-the-envelope capacity math, API & DB design, caching/sharding/replication, failure modes, bottlenecks, and defensible trade-offs | Batch 10 (`12-HLD-System-Design/` — 16 full systems + SVGs) |
| **Testing & Quality** | Uses SonarQube after writing code; basic JUnit tests | Builds fast, reliable test pyramids (unit, `MockMvc`, Testcontainers, contract, Angular, E2E), interprets mutation/coverage gaps honestly | Batch 11 (`13-Testing/`) |
| **DevOps, Cloud & Security** | Sees apps deployed in cloud; uses Git | Writes multi-stage Dockerfiles, Compose, K8s manifests, GitHub Actions CI/CD, understands AWS VPC/IAM/RDS/ALB/CloudWatch, Terraform basics, OWASP Top 10 remediation | Batch 11 (`14-DevOps-Cloud/`, `15-Security/`) |
| **Ownership & Communication** | Implements assigned tickets; participates in standups | Clarifies ambiguity proactively, writes design docs/ADRs, conducts strong code reviews, runs blameless RCAs, communicates trade-offs concisely | Batch 1 ([00-Career-Preparation/](00-Career-Preparation/README.md), [question-skills/](question-skills/README.md)) |

---

## Personal Gap Self-Rating Worksheet

Score yourself honestly from **1 (Surface)** to **5 (Can teach & debug in prod)** before starting each domain and again after completing its assessment:

| Domain | Before | After | Biggest Specific Gap to Close |
|---|---:|---:|---|
| 00 Career & Engineering Ownership | — / 5 | — / 5 | |
| 01 Core Java, JVM & Concurrency | — / 5 | — / 5 | |
| 02 DSA (Java) | — / 5 | — / 5 | |
| 03 Database Internals & SQL | — / 5 | — / 5 | |
| 04 Spring Framework Internals | — / 5 | — / 5 | |
| 05 Spring Boot, JPA & Transactions | — / 5 | — / 5 | |
| 06 Spring Security, JWT & OAuth2 | — / 5 | — / 5 | |
| 07 Microservices, Kafka & Resilience | — / 5 | — / 5 | |
| 08 Angular, TypeScript, RxJS & Signals | — / 5 | — / 5 | |
| 09 Full-Stack Architecture | — / 5 | — / 5 | |
| 10 Design Patterns | — / 5 | — / 5 | |
| 11 LLD / Machine Coding | — / 5 | — / 5 | |
| 12 HLD / System Design | — / 5 | — / 5 | |
| 13 Testing & Quality | — / 5 | — / 5 | |
| 14 DevOps & Cloud | — / 5 | — / 5 | |
| 15 Application Security | — / 5 | — / 5 | |
| 16 Engineering Practices & SRE | — / 5 | — / 5 | |
| 17 End-to-End Projects (6) | — / 5 | — / 5 | |
| 18 Product-Company Interviews | — / 5 | — / 5 | |

> **Remember:** Score yourself **after explaining the topic aloud without notes** — recognition while reading is not mastery.
