# Java Full-Stack Product Engineering

> **Your complete, production-grade engineering handbook** — taking you from fundamentals through internals, real-world architecture, six production-style projects, and **SDE-2 product-company interview readiness**.

---

## Baseline Technology Stack & Versions

| Layer | Primary Baseline | Notes |
|---|---|---|
| **Language** | **Java 21 LTS** (Eclipse Adoptium) | Also notes Java 17/8 compatibility and newer preview/GA differences |
| **Build Tools** | **Maven 3.9.x** (primary) | Gradle Kotlin/Groovy equivalents documented as reference |
| **Backend** | **Spring Framework 6.2**, **Spring Boot 3.4/3.5**, **Spring Security 6.4** | REST, JPA/Hibernate 6.x, `@Transactional`, OpenAPI, Actuator |
| **Frontend** | **Angular 19+** (Standalone + Signals + RxJS), **TypeScript 5.x**, HTML, CSS | **Angular exclusively — no React** |
| **Databases** | **PostgreSQL 16/17** (primary), **MySQL 8.4 LTS** (diff notes), **Redis 7**, **MongoDB 7/8** | Dialect explicitly labeled whenever SQL differs |
| **Messaging** | **Apache Kafka** (KRaft mode) | Topics, partitions, consumer groups, outbox, Saga, idempotency |
| **Testing** | JUnit 5, Mockito, `MockMvc`, Testcontainers, REST Assured, Angular Testing, SonarQube | Executed results reported honestly; unrun code labeled |
| **DevOps & Cloud** | Linux, Git, Docker, Kubernetes, GitHub Actions, Jenkins, **AWS** + **Terraform** | Hands-on Spring Boot & Angular deployment |
| **Diagrams** | **Verified SVG assets only** | **Zero Mermaid diagrams anywhere** |

---

## Central Navigation

### Core Guides
- [Master Curriculum (All 20 Domains)](MASTER-CURRICULUM.md)
- [Learning Roadmap & Prerequisites](LEARNING-ROADMAP.md)
- [Gap Analysis (5 YoE → SDE-2)](GAP-ANALYSIS.md)
- [Progress Tracker](PROGRESS-TRACKER.md)
- [Topic Index](TOPIC-INDEX.md)
- [Engineering Glossary (A–Z)](GLOSSARY.md)
- [Learning Strategy](LEARNING-STRATEGY.md)

### Quick Hubs
- [00 — Career Preparation & Software Engineering](00-Career-Preparation/README.md)
- [Question-Asking & Technical Communication](question-skills/README.md)
- [Coding Practice Hub](coding-practice/README.md) ([Catalog](coding-practice/PROBLEM-CATALOG.md) · [Daily Tracker](coding-practice/DAILY-PRACTICE-TRACKER.md))
- [Assessments Hub](assessments/README.md)

### Integrated Learning Architecture

![Java Full-Stack Product Engineering 20-Domain & 14-Batch Map](assets/system-design/engineering-learning-map.svg)

*Figure 1: Complete dependency flow across all 20 curriculum domains, cross-cutting practice modules, and the 6 real-world projects.*

---

## All 20 Curriculum Domains

| # | Domain | Status | Folder |
|---|---|---|---|
| 00 | Career Preparation & Software Engineering | **Complete** | [00-Career-Preparation/](00-Career-Preparation/README.md) |
| 01 | Core Java (Fundamentals → JVM → Concurrency) | **Complete** | [01-Core-Java/](01-Core-Java/README.md) |
| 02 | Data Structures & Algorithms (Java) | **Complete** | [02-DSA/](02-DSA/README.md) |
| 03 | Database Engineering & SQL (PG, MySQL, Redis, Mongo) | **Complete** | [03-Database-Engineering/](03-Database-Engineering/README.md) |
| 04 | Spring Framework | **Complete** | [04-Spring-Framework/](04-Spring-Framework/README.md) |
| 05 | Spring Boot, JPA/Hibernate & Transactions | **Complete** | [05-Spring-Boot/](05-Spring-Boot/README.md) |
| 06 | Spring Security (JWT, RBAC, OAuth2/OIDC) | **Complete** | [06-Spring-Security/](06-Spring-Security/README.md) |
| 07 | Microservices & Distributed Systems | **Complete** | [07-Microservices/](07-Microservices/README.md) |
| 08 | Angular & TypeScript | **Complete** | [08-Angular/](08-Angular/README.md) |
| 09 | Full-Stack Architecture (10-Stage Flow) | **Complete** | [09-Full-Stack-Architecture/](09-Full-Stack-Architecture/README.md) |
| 10 | Software Design Patterns (31 GoF + Enterprise) | **Complete** | [10-Software-Design-Patterns/](10-Software-Design-Patterns/README.md) |
| 11 | Low-Level Design (12 Full Systems) | **Complete** | [11-LLD/](11-LLD/README.md) |
| 12 | High-Level Design & System Design (16 Full Systems) | **Complete** | [12-HLD-System-Design/](12-HLD-System-Design/README.md) |
| 13 | Testing & Quality Engineering | **Complete** | [13-Testing/](13-Testing/README.md) |
| 14 | DevOps & Cloud (Docker, K8s, CI/CD, AWS, Terraform) | **Complete** | [14-DevOps-Cloud/](14-DevOps-Cloud/README.md) |
| 15 | Application Security (OWASP Top 10 & Secure Coding) | **Complete** | [15-Security/](15-Security/README.md) |
| 16 | Engineering Practices (Clean Code, RCA, SRE) | **Complete** | [16-Engineering-Practices/](16-Engineering-Practices/README.md) |
| 17 | Six Real-World Projects | **Complete** | [17-Real-World-Projects/](17-Real-World-Projects/README.md) |
| 18 | Product-Company Interview Preparation (27 Tracks) | **Complete** | [18-Product-Company-Interviews/](18-Product-Company-Interviews/README.md) |
| 19 | Revision Handbooks & Final Audit (14 Handbooks) | **Complete** | [19-Revision/](19-Revision/README.md) |

**All 20 curriculum domains, cross-cutting practice banks, 107 verified SVGs, and assessments are live and link-audited.**

---

## How Every Concept Is Taught

1. **Progressive Depth:** Fundamentals → Practical → Intermediate → Advanced → Production → SDE-2 Interview Readiness.
2. **Consistent Labels:** **Concept**, **Why it matters**, **Internal working**, **Practical example**, **Production consideration**, **Interview insight**, **Common mistake**, **Remember**.
3. **5 Distinct Example Levels:** Beginner, Practical, Enterprise, Production, and Interview — never recycling one trivial example across levels.
4. **Honest Technical Verification:** Runnable code is compiled/tested where the local toolchain permits; illustrative query plans, cloud architectures, and unexecuted distributed demos are explicitly labeled as illustrative/unexecuted.
5. **Independent Practice First:** Coding problem files provide statements, constraints, examples, and progressive hints. Complete solutions live separately in `coding-practice/solutions/`.
