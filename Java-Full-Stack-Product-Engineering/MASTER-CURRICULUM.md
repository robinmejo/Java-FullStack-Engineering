# Master Curriculum

## Curriculum Status Model

- **Fundamental:** required for an accurate mental model and debugging.
- **Intermediate:** required for daily production engineering.
- **Advanced:** required for architecture, scaling, and senior interview discussions.
- **Production:** required for operating reliable software.
- **Interview:** useful for clearly demonstrating competence.

## 00 - Career and Engineering Preparation

**Learning objectives:** understand product-company ownership, technical communication, SDLC, estimation, code reviews, incidents, and SDE-2 expectations.

**Topics:** product vs services, requirement analysis, documentation, Agile, planning, estimation, debugging, RCA, cross-functional work.

**Prerequisites:** none. **Dependencies:** all domains. **Levels:** fundamental to advanced. **Importance:** production high; interview high.

## 01 - Core Java

**Learning objectives:** understand Java fundamentals, OOP, collections, modern language features, exceptions, JVM internals, and concurrency.

**Topics:** JDK/JRE/JVM, bytecode, classes, OOP, SOLID, collections, HashMap internals, streams, exceptions, class loading, memory, GC, JIT, threads, locks, atomic classes, executors, CompletableFuture, virtual threads.

**Prerequisites:** variables and basic control flow. **Dependencies:** DSA, Spring, testing. **Levels:** beginner through advanced. **Importance:** production critical; interview critical.

## 02 - DSA

**Learning objectives:** analyze correctness and complexity, recognize patterns, implement robust Java solutions, and explain tradeoffs.

**Topics:** complexity, arrays, strings, hashing, linked lists, stacks, queues, trees, heaps, graphs, tries, union-find, recursion, sorting, searching, two pointers, sliding window, dynamic programming, graph algorithms, monotonic structures, bit manipulation.

**Prerequisites:** Java fundamentals. **Dependencies:** coding interviews and JVM reasoning. **Levels:** beginner through SDE-2. **Importance:** interview critical; production moderate.

## 03 - Database Engineering

**Learning objectives:** model data, write correct SQL, optimize queries, choose isolation levels, and operate relational and non-relational systems.

**Topics:** ER modeling, normalization, SQL, joins, CTEs, windows, indexes, execution plans, transactions, ACID, isolation, MVCC, locking, pooling, replication, partitioning, MySQL, PostgreSQL, Redis, MongoDB.

**Prerequisites:** Core Java and basic data structures. **Dependencies:** Spring Data JPA and microservices. **Levels:** fundamental through advanced.

## 04 - Spring Framework

**Learning objectives:** explain IoC and DI, bean lifecycle, proxy behavior, configuration, events, and AOP.

**Prerequisites:** Java OOP, interfaces, annotations, reflection basics.

## 05 - Spring Boot

**Learning objectives:** build REST APIs and persistent services with validation, transactions, exception handling, configuration, and observability.

**Prerequisites:** Spring Framework, JPA fundamentals, HTTP, SQL.

## 06 - Spring Security

**Learning objectives:** design authentication and authorization flows, JWT and OAuth2 boundaries, password handling, CORS, CSRF, and API controls.

**Prerequisites:** HTTP, Spring MVC, filters, cryptography fundamentals.

## 07 - Microservices and Distributed Systems

**Learning objectives:** decompose systems, communicate between services, preserve consistency, handle failures, and observe distributed execution.

**Topics:** bounded contexts, API gateways, REST/gRPC, Kafka, Redis, idempotency, outbox, sagas, CQRS, retries, timeouts, circuit breakers, tracing.

**Prerequisites:** Spring Boot, database transactions, networking, concurrency.

## 08 - Angular and TypeScript

**Learning objectives:** build typed, maintainable Angular applications with strong HTTP, form, routing, RxJS, signal, change detection, security, and testing knowledge.

**Prerequisites:** JavaScript/HTML/CSS fundamentals and REST concepts.

## 09 - Full-Stack Architecture

**Learning objectives:** trace browser-to-database requests and integrate frontend, backend, authentication, validation, files, pagination, testing, deployment, and troubleshooting.

**Prerequisites:** Spring Boot, Angular, security, database engineering.

## 10 - Software Design Patterns

**Learning objectives:** recognize and implement patterns only when they solve a real problem; compare patterns and architectural styles.

**Prerequisites:** Java OOP and SOLID.

## 11 - Low-Level Design

**Learning objectives:** translate requirements into responsibilities, relationships, APIs, concurrency rules, tests, and extensible implementations.

**Prerequisites:** OOP, SOLID, collections, design patterns.

## 12 - High-Level Design

**Learning objectives:** estimate capacity, design APIs and data models, select databases, scale components, cache, partition, tolerate failures, and defend tradeoffs.

**Prerequisites:** distributed systems fundamentals, database engineering, networking.

## 13 - Testing and Quality

**Learning objectives:** write isolated unit tests, integration tests, API tests, contract tests, E2E tests, and meaningful failure assertions.

**Prerequisites:** Java, Spring, Angular, and a build tool.

## 14 - DevOps and Cloud

**Learning objectives:** operate Linux and networked applications, build and deploy containers, run pipelines, configure Kubernetes, and use basic AWS services.

**Prerequisites:** Git, HTTP, JVM basics, shell fundamentals.

## 15 - Application Security

**Learning objectives:** identify OWASP risks, apply secure coding, validate inputs, protect secrets, test vulnerabilities, and perform threat modeling.

**Prerequisites:** web security, Spring Security, SQL, browser behavior.

## 16 - Engineering Practices

**Learning objectives:** improve code quality, reviews, debugging, profiling, documentation, incidents, technical debt, and release management.

**Prerequisites:** real implementation experience.

## 17 - Real-World Projects

**Learning objectives:** integrate curriculum topics into complete systems and explain architecture decisions.

**Prerequisites:** progression through previous phases.

## 18 - Product-Company Interview Preparation

**Learning objectives:** communicate direct answers, implementation reasoning, follow-ups, tradeoffs, production behavior, and SDE-2 ownership.

**Prerequisites:** relevant domain fundamentals.

## 19 - Revision

**Learning objectives:** retain and retrieve definitions, comparisons, internals, patterns, checklists, and interview answers.

## 20 - Coding Practice and Problem-Solving

**Learning objectives:** write code independently, understand unfamiliar codebases, implement complete features, test and debug failures, optimize from evidence, and explain technical decisions.

**Topics:** five difficulty levels; Java/DSA/SQL/backend/Angular/full-stack practice; progressive hints and separate solutions; coding interview workflow; requirements clarification; code review; debugging; daily attempt tracking; independence and delayed-recall assessment.

**Prerequisites:** none for beginner practice; each exercise states its own domain prerequisites. **Dependencies:** all curriculum domains. **Levels:** beginner through SDE-2/product-company. **Importance:** production critical; interview critical.

