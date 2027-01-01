# Engineering Glossary (A–Z)

> Concise, technically accurate definitions used consistently across all 20 domains. Deep explanations live in the respective domain guides.

| Term | Definition | Primary Domain |
|---|---|---|
| **ACID** | Atomicity, Consistency, Isolation, Durability — properties guaranteeing reliable relational transactions even amid concurrent access and crashes. | 03 Databases |
| **ADR** | Architecture Decision Record — short versioned document capturing context, options considered, chosen decision, and consequences/trade-offs. | 00 Career / 16 Practices |
| **AOP** | Aspect-Oriented Programming — modularizing cross-cutting concerns (logging, transactions, security) via proxies, pointcuts, and advice. | 04 Spring |
| **API Gateway** | Single entry point for client requests handling routing, auth token verification, rate limiting, TLS termination, and request aggregation. | 07 Microservices |
| **Backpressure** | Mechanism allowing a slower consumer to signal or limit how fast a producer sends data so buffers and memory do not overflow. | 07 / 12 HLD |
| **Bean** | Object instantiated, assembled, and managed by the Spring IoC container. | 04 Spring |
| **Bounded Context** | Explicit DDD boundary within which a domain model and ubiquitous language have one consistent meaning. | 07 Microservices |
| **Bulkhead** | Fault-isolation pattern partitioning resources (e.g., thread pools, connection pools) so one failing dependency cannot starve the whole system. | 07 Microservices |
| **CAP Theorem** | During a network partition (`P`), a distributed data store must choose between linearizable consistency (`C`) and availability (`A`). | 12 HLD |
| **CAS** | Compare-And-Swap — atomic CPU instruction enabling lock-free algorithms and Java `Atomic*` classes. | 01 Core Java |
| **Change Detection** | Angular's mechanism for checking reactive/component state and updating the DOM (`Default`, `OnPush`, or Signals/Zoneless). | 08 Angular |
| **Circuit Breaker** | Resilience state machine (`CLOSED` → `OPEN` → `HALF_OPEN`) that fails fast when a downstream service is repeatedly unhealthy. | 07 Microservices |
| **Covering Index** | Index containing every column required by a query, allowing an index-only scan without reading table heap rows. | 03 Databases |
| **CQRS** | Command Query Responsibility Segregation — separating write models from read models so each can scale and optimize independently. | 07 Microservices |
| **CSRF** | Cross-Site Request Forgery — attack tricking an authenticated browser into issuing unintended state-changing requests. | 06 / 15 Security |
| **Deadlock** | Circular wait where two or more threads or DB transactions hold locks each other needs, halting progress until detected or timed out. | 01 Java / 03 DB |
| **Dependency Injection (DI)** | Supplying an object's collaborators from outside (preferably via constructor) rather than constructing them internally. | 04 Spring / 10 Patterns |
| **Dirty Checking** | Hibernate comparing a managed entity's current state against its snapshot at flush/commit time to generate minimal `UPDATE` SQL. | 05 Spring Boot |
| **DTO** | Data Transfer Object — explicit contract object decoupling API payloads from internal persistence entities. | 05 Boot / 09 Full-Stack |
| **Eventual Consistency** | Consistency model where replicas converge to the same state over time after writes stop, rather than instantaneously on read. | 07 / 12 HLD |
| **Fail-Fast Iterator** | Java iterator that throws `ConcurrentModificationException` on best-effort detection of structural modification outside the iterator. | 01 Core Java |
| **GC (Garbage Collection)** | Automatic JVM reclamation of heap objects no longer reachable from GC roots (e.g., G1GC, ZGC, Parallel GC). | 01 Core Java |
| **Happens-Before** | Java Memory Model partial ordering guaranteeing that writes from one action are visible to another. | 01 Core Java |
| **Idempotency** | Property where performing an operation multiple times produces the same final system state as performing it once (critical for retries and payments). | 07 / 17 Projects |
| **IDOR** | Insecure Direct Object Reference — broken access control allowing a user to read/modify another user's resource by guessing an identifier. | 15 Security |
| **IoC** | Inversion of Control — delegating object creation and lifecycle control to a container/framework instead of caller code. | 04 Spring |
| **JIT Compiler** | Just-In-Time compiler inside the JVM that compiles hot bytecode paths into native machine code at runtime. | 01 Core Java |
| **JWT** | JSON Web Token — compact, URL-safe, signed (JWS) or encrypted (JWE) token encoding claims for stateless verification. | 06 Spring Security |
| **Latency vs. Throughput** | Latency is time to complete one request (often p50/p95/p99); throughput is requests completed per unit time. | 12 HLD |
| **MVCC** | Multi-Version Concurrency Control — DB mechanism keeping row versions so readers rarely block writers and vice versa. | 03 Databases |
| **N+1 Query Problem** | ORM anti-pattern executing 1 query for N parent rows followed by N extra queries to load each child association. | 05 Spring Boot |
| **Observability** | Ability to infer internal system state from external outputs: logs, metrics, and distributed traces. | 07 / 14 DevOps |
| **OIDC** | OpenID Connect — identity layer built on OAuth 2.0 providing standardized user authentication (`id_token`). | 06 Spring Security |
| **Optimistic Locking** | Concurrency control assuming conflicts are rare; verifies a `@Version` column at commit/update time instead of holding row locks. | 03 DB / 05 JPA |
| **PACELC** | Extension of CAP: if Partitioned choose `A` or `C`; Else choose between Latency (`L`) and Consistency (`C`). | 12 HLD |
| **Persistence Context** | JPA's first-level cache tracking managed entity instances within a session/transaction lifecycle. | 05 Spring Boot |
| **PKCE** | Proof Key for Code Exchange — OAuth 2.0 extension preventing authorization-code interception attacks in SPAs and native apps. | 06 / 15 Security |
| **Rate Limiting** | Throttling incoming requests (token bucket, leaky bucket, fixed/sliding window) to protect capacity and prevent abuse. | 11 LLD / 12 HLD |
| **RBAC** | Role-Based Access Control — assigning permissions to roles and roles to users/principals. | 06 Spring Security |
| **RCA** | Root Cause Analysis — structured blameless investigation identifying why an incident happened and preventive actions. | 00 / 16 Practices |
| **RxJS** | Reactive Extensions for JavaScript — library for composing asynchronous/event-based programs using Observables and operators. | 08 Angular |
| **Saga Pattern** | Coordinating multi-service transactions via local transactions + compensating actions (choreography or orchestration). | 07 Microservices |
| **SDE-2** | Mid-to-senior software engineer expected to own features end-to-end, design clean modules, handle production issues, and mentor peers. | 00 Career |
| **Sharding** | Horizontal partitioning of data across independent database nodes/instances to scale writes and storage. | 03 DB / 12 HLD |
| **Signal (Angular)** | Fine-grained reactive primitive holding a value and notifying interested consumers (`computed`, `effect`, templates) synchronously. | 08 Angular |
| **SLO / SLI / SLA** | SLI is a measured reliability indicator; SLO is the internal target; SLA is the contractual commitment with consequences. | 16 Practices |
| **SOLID** | Five OOP design principles: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion. | 01 Java / 10 Patterns |
| **SSRF** | Server-Side Request Forgery — flaw causing a server to issue HTTP requests to unintended internal/external targets. | 15 Security |
| **Transactional Outbox** | Pattern writing domain data and outgoing event rows inside one DB transaction, then relaying events reliably to a broker. | 07 Microservices |
| **Virtual Thread** | Lightweight JDK 21 user-mode thread scheduled by the JVM onto carrier platform threads, enabling high-concurrency blocking I/O. | 01 Core Java |
| **XSS** | Cross-Site Scripting — injecting malicious scripts into trusted web pages executed by victims' browsers. | 08 / 15 Security |
