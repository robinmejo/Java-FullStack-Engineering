# Progress Tracker

> Updated after every completed batch. Records completed topics, remaining scope, generated & missing diagrams, technical decisions, limitations, and audit results.

---

## Overall Batch Status

| Batch | Scope | Status | Verification Notes |
|---|---|---|---|
| **1** | Tooling, Root Docs, Domain 00, `question-skills/`, `coding-practice/` & `assessments/` hubs | **Complete** | Passed `scripts/audit_repo.py` (0 errors, 0 Mermaid, 1 verified SVG) |
| **2** | Domain 01: Core Java + SVGs + Java Coding Practice | **Complete** | 16 deep guides, 10 verified SVGs, 5 Java 21 solutions compiled & passed |
| **3** | Domain 02: DSA (Java) + 14-step pattern guides + SVGs | **Complete** | 12 modules, 12 verified SVGs, `DsaPatternsSuite.java` (9/9 assertions passed) |
| **4** | Domain 03: Database Engineering & SQL (PG, MySQL, Redis, Mongo) + SVGs | Pending | — |
| **5** | Domains 04 & 05: Spring Framework, Spring Boot, JPA/Hibernate & `@Transactional` | Pending | — |
| **6** | Domain 06: Spring Security (JWT, RBAC, OAuth2/OIDC, Web Security) | Pending | — |
| **7** | Domains 08 & 09: Angular/TypeScript & Full-Stack Architecture | Pending | — |
| **8** | Domain 07: Microservices & Distributed Systems (Kafka, Saga, Outbox, Resilience) | Pending | — |
| **9** | Domains 10 & 11: Design Patterns (31) & LLD (12 Full Systems) | Pending | — |
| **10** | Domain 12: HLD & System Design (16 Full Systems) | Pending | — |
| **11** | Domains 13, 14, 15 & 16: Testing, DevOps/Cloud, Security, Engineering Practices | Pending | — |
| **12** | Domain 17: Six Real-World Projects (28 sections each) | Pending | — |
| **13** | Domain 18: Product-Company Interview Preparation (27 tracks) | Pending | — |
| **14** | Domain 19: Revision Handbooks (14), Assessments & Final Repository Audit | Pending | — |

---

## Recorded Technical Decisions & Assumptions

1. **Nested repository directory:** Content lives inside `Java-Full-Stack-Product-Engineering/` (matching `Prompt.txt` and workspace root `README.md`).
2. **Baseline versions:** Java 21 LTS, Maven 3.9.x, Spring Framework 6.2, Spring Boot 3.4/3.5, Spring Security 6.4, Angular 19+ (standalone, Signals, RxJS), TypeScript 5.x, PostgreSQL 16/17 (primary SQL dialect), MySQL 8.4 LTS (diff notes), Redis 7, MongoDB 7/8, Apache Kafka (KRaft mode), AWS + Terraform.
3. **Diagram standard:** Zero Mermaid anywhere. All diagrams are generated programmatically as verified SVG files via `scripts/svg_builder.py` (Python 3.12). Graphviz `dot` is not installed locally.
4. **Build/runtime environment notes:** Local machine has JDK 21.0.12, Maven 3.9.16, Node/npm, Angular CLI (`ng`), Python 3.12, Docker Desktop, and Git. **Gradle is not installed** — Gradle configs are documented as reference only.
5. **Link hygiene:** Navigation links are activated only once target files exist on disk so `scripts/audit_repo.py` passes with 0 errors after every batch.
6. **Extra `assets/` folders:** Added `dsa/`, `patterns/`, `lld/`, `security/` alongside the 8 required folders for clean asset organization.
7. **Solutions separation:** Independent practice problem files never reveal full solutions inline; solutions live strictly in `coding-practice/solutions/`.

---

## Completed Items Log

### Batch 1
- `scripts/svg_builder.py` — reusable programmatic SVG generator with XML check.
- `scripts/audit_repo.py` — automated audit (zero Mermaid, link check, SVG XML/viewBox check, empty-file check).
- Workspace root `README.md` updated to valid links.
- All 8 root hub docs created (`README.md`, `MASTER-CURRICULUM.md`, `LEARNING-ROADMAP.md`, `GAP-ANALYSIS.md`, `PROGRESS-TRACKER.md`, `TOPIC-INDEX.md`, `GLOSSARY.md`, `LEARNING-STRATEGY.md`).
- Domain `00-Career-Preparation/` complete (`README.md` + 6 deep topic guides).
- `question-skills/` complete (`README.md` + 7 deep guides incl. DSA/Backend/DB checklists & 11 reusable AI prompt packs).
- `coding-practice/` initialized (`README.md`, `PROBLEM-CATALOG.md`, `DAILY-PRACTICE-TRACKER.md`).
- `assessments/` initialized (`README.md`).
- `assets/system-design/engineering-learning-map.svg` generated and verified.

### Batch 2 (`01-Core-Java/`)
- `01-Core-Java/README.md` + **16 deep guides** covering A–H (Fundamentals, OOP/SOLID, Collections/`HashMap`, Modern Java 8/9–21, Exceptions, JVM/Memory/GC/JIT, Concurrency/JMM/Virtual Threads, Generics/Reflection/Annotations/Enums/Inner Classes/Serialization/NIO.2/JDBC/Networking/Modules/Profiling).
- **10 verified SVGs** in `assets/java/`.
- **5 coding problem files** (hints only, no solutions inline) + **5 separated solution writeups** + **5 JDK 21 `.java` files** compiled & executed (`ALL TESTS PASSED` across all 5!).
- Audit after Batch 2: 55 MD files (3,371 lines, 31,047 words), 11 SVGs, 5 Java files, 0 warnings, 0 errors.

### Batch 3 (`02-DSA/`)
- `02-DSA/README.md` + `00-complexity-and-problem-solving-method.md` + 10 deep pattern modules (`01-arrays-strings-hashing` through `10-bit-manipulation-intervals-matrix`).
- **12 verified SVGs** in `assets/dsa/`.
- `coding-practice/solutions/collections/DsaPatternsSuite.java` compiled & executed on JDK 21 (**9/9 assertions passed**).
- Audit after Batch 3: **67 MD files (4,062 lines, 35,845 words), 23 SVGs, 6 Java files, 0 warnings, 0 errors.**

---

## Missing / Deferred Diagrams Log

*(No missing diagrams in Batch 1. Track any deferred diagram here immediately with reason and target batch.)*

| Diagram | Target Folder | Planned Batch | Reason / Status |
|---|---|---|---|
| — | — | — | None deferred yet |

---

## Incomplete Sections / Limitations Log

- Domains `01` through `19` are scheduled sequentially across Batches 2–14.
- Code/project modules requiring external Maven/npm downloads or running Docker services (PostgreSQL/Kafka/Redis) will be clearly marked *compiled/tested* vs. *illustrative/unexecuted*.

---

## Daily Learning & Coding Log Summary

Use [coding-practice/DAILY-PRACTICE-TRACKER.md](coding-practice/DAILY-PRACTICE-TRACKER.md) for daily problem-by-problem tracking (attempts, hints, independence, optimization, review notes).
