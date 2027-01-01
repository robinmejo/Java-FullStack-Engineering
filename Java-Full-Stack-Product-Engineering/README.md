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

### Active Modules (Batch 1 Complete)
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
| 03 | Database Engineering & SQL (PG, MySQL, Redis, Mongo) | Pending (Batch 4) | `03-Database-Engineering/` |
| 04 | Spring Framework | Pending (Batch 5) | `04-Spring-Framework/` |
| 05 | Spring Boot, JPA/Hibernate & Transactions | Pending (Batch 5) | `05-Spring-Boot/` |
| 06 | Spring Security (JWT, RBAC, OAuth2/OIDC) | Pending (Batch 6) | `06-Spring-Security/` |
| 07 | Microservices & Distributed Systems | Pending (Batch 8) | `07-Microservices/` |
| 08 | Angular & TypeScript | Pending (Batch 7) | `08-Angular/` |
| 09 | Full-Stack Architecture (10-Stage Flow) | Pending (Batch 7) | `09-Full-Stack-Architecture/` |
| 10 | Software Design Patterns (31 GoF + Enterprise) | Pending (Batch 9) | `10-Software-Design-Patterns/` |
| 11 | Low-Level Design (12 Full Systems) | Pending (Batch 9) | `11-LLD/` |
| 12 | High-Level Design & System Design (16 Full Systems) | Pending (Batch 10) | `12-HLD-System-Design/` |
| 13 | Testing & Quality Engineering | Pending (Batch 11) | `13-Testing/` |
| 14 | DevOps & Cloud (Docker, K8s, CI/CD, AWS, Terraform) | Pending (Batch 11) | `14-DevOps-Cloud/` |
| 15 | Application Security (OWASP Top 10 & Secure Coding) | Pending (Batch 11) | `15-Security/` |
| 16 | Engineering Practices (Clean Code, RCA, SRE) | Pending (Batch 11) | `16-Engineering-Practices/` |
| 17 | Six Real-World Projects | Pending (Batch 12) | `17-Real-World-Projects/` |
| 18 | Product-Company Interview Preparation (27 Tracks) | Pending (Batch 13) | `18-Product-Company-Interviews/` |
| 19 | Revision Handbooks & Final Audit (14 Handbooks) | Pending (Batch 14) | `19-Revision/` |

*(Note: Links in the table above are activated immediately when each batch lands so every single link in this repository always resolves cleanly.)*

---

## How Every Concept Is Taught

1. **Progressive Depth:** Fundamentals → Practical → Intermediate → Advanced → Production → SDE-2 Interview Readiness.
2. **Consistent Labels:** **Concept**, **Why it matters**, **Internal working**, **Practical example**, **Production consideration**, **Interview insight**, **Common mistake**, **Remember**.
3. **5 Distinct Example Levels:** Beginner, Practical, Enterprise, Production, and Interview — never recycling one trivial example across levels.
4. **Honest Technical Verification:** Runnable code is compiled/tested where the local toolchain permits; illustrative query plans, cloud architectures, and unexecuted distributed demos are explicitly labeled as illustrative/unexecuted.
5. **Independent Practice First:** Coding problem files provide statements, constraints, examples, and progressive hints. Complete solutions live separately in `coding-practice/solutions/`.
