# Master Curriculum — All 20 Domains

> Complete, unabridged syllabus mapped from `Prompt.txt`. **Zero topics skipped or simplified.** Every sub-topic will be populated with deep engineering notes, internal workings, progressive code examples, SQL schemas/results, SVG diagrams, exercises, and interview insights.

---

## Domain 00: Career Preparation & Software Engineering — **Complete**
See [00-Career-Preparation/README.md](00-Career-Preparation/README.md).
- Product-based vs. service-based companies · SDE-1 vs. SDE-2 expectations · Engineering ownership · Ticket-implementer vs. end-to-end owner
- Functional & non-functional requirements · SDLC · Agile & Scrum · Sprint planning · Estimation · Prioritization
- Technical documentation · Code reviews · Pull requests · Git branching strategies
- Technical decision-making · Design discussions · Collaboration · Engineering communication
- Production debugging · Incident management · Root cause analysis · Technical debt · Maintainability · Reliability · Performance

## Domain 01: Core Java *(Batch 2)*
- **A. Fundamentals:** JDK/JRE/JVM, compilation & execution, source/bytecode/machine code, variables, primitives, references, casting, operators, conditionals, loops, methods, arrays, Strings, immutability, String pool, `StringBuilder`/`StringBuffer`, wrapper classes, autoboxing/unboxing, packages, access modifiers, `static`, `final`, CLI args.
- **B. OOP:** Classes, objects, constructors, encapsulation, inheritance, polymorphism, abstraction, interfaces, abstract classes, overloading, overriding, dynamic method dispatch, composition, aggregation, association, object lifecycle, `equals()`, `hashCode()`, SOLID principles.
- **C. Collections Framework:** `Iterable`, `Collection`, `List`, `ArrayList`, `LinkedList`, `Vector`, `Stack`, `Set`, `HashSet`, `LinkedHashSet`, `TreeSet`, `Queue`, `Deque`, `PriorityQueue`, `Map`, `HashMap`, `LinkedHashMap`, `TreeMap`, `Hashtable`, `ConcurrentHashMap`, `Iterator`, `ListIterator`, `Comparable`, `Comparator`, hashing & collisions, `HashMap`/`HashSet` internals (with SVGs), fail-fast, immutable & thread-safe collections, complexity analysis.
- **D. Modern Java (8/9+/21):** Lambdas, functional interfaces (`Predicate`, `Function`, `Consumer`, `Supplier`), method references, Stream API (intermediate/terminal/lazy), `Optional`, default/static interface methods, Date & Time API, Java 9+ features, records, sealed classes, pattern matching, switch expressions, text blocks, virtual threads, version compatibility.
- **E. Exception Handling:** Hierarchy, checked/unchecked/Error, `try`/`catch`/`finally`, `throw`/`throws`, custom exceptions, try-with-resources, propagation, best practices.
- **F. JVM & Memory Management:** JVM architecture, class loading & hierarchy, bytecode, runtime data areas, heap/stack/metaspace, object allocation, GC & algorithms, memory leaks, JIT compiler, tuning, profiling, troubleshooting, Java spec guarantees vs. JDK implementation details.
- **G. Multithreading & Concurrency:** Process vs. thread, lifecycle, `Runnable`/`Callable`, `synchronized`, `volatile`, locks, `ReentrantLock`, atomics, race conditions, deadlocks, starvation, thread pools, `ExecutorService`, `CompletableFuture`, `ForkJoinPool`, concurrent collections, JMM, happens-before, virtual threads, debugging.
- **H. Other Java Topics:** Generics, reflection, annotations, serialization, file handling, inner classes, enum, JDBC, networking APIs, modules, profiling.

## Domain 02: Data Structures & Algorithms — Java *(Batch 3)*
- Big O, time & space complexity, arrays, strings, hashing (`HashMap`/`HashSet`), linked lists, stacks, queues, deques, trees, binary trees, BST, heaps, priority queues, graphs, tries, DSU, recursion, backtracking, sorting, searching, binary search patterns, two pointers, sliding window, prefix sums, difference arrays, monotonic stack, monotonic queue, greedy, dynamic programming, BFS, DFS, topological sort, shortest path, MST, bit manipulation, intervals, matrix problems.
- **Mandatory 14-step pattern method:** Concept → use case → simple example → brute force → limitations → bottleneck → optimized → both Java implementations → step-by-step dry run → time/space → edge cases → variations → follow-ups.

## Domain 03: Database Engineering & SQL *(Batch 4)*
- **A. Fundamentals:** DBMS, RDBMS, relational model, tables/rows/columns, PK/FK/unique/check constraints, relationships, ER modeling, normalization, denormalization, referential integrity.
- **B. SQL:** `SELECT`/`INSERT`/`UPDATE`/`DELETE`, `WHERE`, `ORDER BY`, `GROUP BY`, `HAVING`, `DISTINCT`, aggregates, all joins (inner/left/right/full/cross/self), subqueries, correlated subqueries, CTEs, recursive CTEs, window functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`), `CASE`, `UNION`/`UNION ALL`, `EXISTS`/`NOT EXISTS`, views, stored procedures, functions, triggers.
- **C. Advanced:** Indexes (B-tree, composite, covering, selection), execution plans, `EXPLAIN`, query optimization, ACID, transactions, isolation levels, dirty/non-repeatable/phantom reads, MVCC, locking, deadlocks, optimistic/pessimistic locking, connection pooling, replication, partitioning, sharding, backup & recovery.
- **Engines:** **PostgreSQL 16/17** (primary), **MySQL 8.4 LTS** (explicit diff notes), **Redis 7**, **MongoDB 7/8**.
- **9-part SQL standard:** DDL, sample rows, query, expected output table, execution logic, edge cases, performance, indexes, business scenario. Never fabricate query plans or benchmarks.

## Domain 04: Spring Framework *(Batch 5)*
- Architecture, IoC, DI, IoC container, `BeanFactory`, `ApplicationContext`, bean lifecycle, scopes, component scanning, XML fundamentals, annotation config, constructor/setter/field injection (and why field injection is discouraged), stereotypes (`@Component`, `@Service`, `@Repository`, `@Controller`), `@Configuration`/`@Bean`, `@Autowired`/`@Qualifier`/`@Primary`, profiles, externalized config, application events/listeners, AOP, advice, pointcuts, proxies, cross-cutting concerns.

## Domain 05: Spring Boot, JPA/Hibernate & Transactions *(Batch 5)*
- **Core & Web:** Architecture, auto-configuration, starters, embedded servers, startup, properties/YAML, profiles, conditionals, bean init, REST controllers, mappings/params/path vars/body, DTOs, entity mapping, validation, global exception handling, `ResponseEntity`, filters, interceptors, pagination, sorting, file uploads, API versioning, OpenAPI, Actuator, health checks, logging, metrics, external config.
- **JPA/Hibernate:** JPA vs. Hibernate, entity lifecycle/states, relationships (1:1, 1:N, N:1, M:N), fetch/cascade types, persistence context, L1/L2 cache, dirty checking, lazy loading, N+1 problem, JPQL, Criteria API, native SQL, pagination, batch operations.
- **Transactions:** `@Transactional`, boundaries, propagation, isolation, rollback rules, proxy-based management, self-invocation pitfall, distributed transaction challenges.
- **End-to-end:** Full browser-to-database request flow.

## Domain 06: Spring Security *(Batch 6)*
- AuthN/AuthZ, security filter chain, `SecurityContext`, `AuthenticationManager`, `AuthenticationProvider`, `UserDetails`, `UserDetailsService`, `PasswordEncoder`, BCrypt, JWT (access, refresh, validation, expiration, revocation), stateless vs. session auth, RBAC, permissions, method-level security, OAuth2, OpenID Connect, resource/auth servers, CORS, CSRF, XSS, SQL injection, security headers, rate limiting, API security, password handling, secrets management. Complete login → token → AuthN/Z flow diagrams + working examples.

## Domain 07: Microservices & Distributed Systems *(Batch 8)*
- Monolith, modular monolith, microservices, decomposition, DDD, bounded contexts, API Gateway, service discovery, centralized config, REST, gRPC, sync vs. async, message brokers, Apache Kafka (topics, partitions, producers, consumers, groups, offsets, delivery semantics), idempotency, EDA, eventual consistency, Saga, transactional outbox, CQRS, distributed transactions, circuit breaker, retry, timeout, bulkhead, rate limiting, load balancing, fault tolerance, distributed tracing, observability, real failure/recovery scenarios.

## Domain 08: Angular & TypeScript *(Batch 7 — No React)*
- **TypeScript:** Types, interfaces, classes, objects, arrays, generics, enums, unions, intersections, narrowing, utility types, type guards, decorators, Promises, async/await, modules.
- **Angular:** Architecture, components, templates, directives, pipes, services, DI, modules, standalone components, lifecycle, inputs/outputs, content projection, data binding, routing, guards, lazy loading, template-driven & reactive forms, validation, `HttpClient`, interceptors, error handling, RxJS (Observables, Subjects, `BehaviorSubject`, operators, sub/unsub), Signals (`computed`, `effect`), state management, NgRx, change detection, `OnPush`, Zone.js, Zoneless Angular, performance, security, testing.

## Domain 09: Full-Stack Architecture *(Batch 7)*
- Browser/frontend/backend architecture, REST communication, API contracts, DTOs, auth, JWT, CORS, error handling, pagination, file uploads, versioning, state management, config, deployment, E2E testing, troubleshooting.
- Complete 10-stage trace: Angular Component → Angular Service → HTTP Request → Spring Security → Controller → Service → Repository → Database → Response → Angular UI.

## Domain 10: Software Design Patterns *(Batch 9)*
- **Creational (5):** Singleton, Factory Method, Abstract Factory, Builder, Prototype.
- **Structural (7):** Adapter, Decorator, Facade, Proxy, Composite, Bridge, Flyweight.
- **Behavioral (9):** Strategy, Observer, Command, Template Method, State, Chain of Responsibility, Iterator, Mediator, Visitor.
- **Enterprise/Architectural (10):** DI, Repository, Unit of Work, Specification, DTO, MVC, Layered, Hexagonal, Clean Architecture, DDD.

## Domain 11: Low-Level Design *(Batch 9)*
- Foundations (14 topics) + **12 complete designs:** Parking Lot, Library Management, Elevator, Movie Ticket Booking, Splitwise, Food Delivery, Notification System, Payment System, Rate Limiter, Logging Framework, Cab Booking, Inventory Management.
- Each includes all 14 required sections + SVG class diagram + Java code + tests + concurrency + trade-offs + follow-ups.

## Domain 12: High-Level Design & System Design *(Batch 10)*
- Foundations (24 topics incl. CAP, PACELC, LB, caching, CDN, replication, sharding, queues, backpressure, serverless) + **16 complete designs:** URL Shortener, WhatsApp, Instagram, YouTube, Netflix, Uber, E-commerce, Banking & Payment, Notification, Chat, Food Delivery, Ticket Booking, Distributed Rate Limiter, File Storage, Search Autocomplete, Logging & Monitoring.
- Each includes all 18 required sections + SVG architecture diagram.

## Domain 13: Testing & Quality Engineering *(Batch 11)*
- Unit, integration, functional, E2E, regression, smoke, performance, load, stress, contract, security testing; JUnit 5, Mockito, `@SpringBootTest`, `MockMvc`, Testcontainers, REST Assured, Angular testing, SonarQube, static analysis.

## Domain 14: DevOps & Cloud *(Batch 11)*
- Linux & networking, Git & Maven/Gradle, Docker & Kubernetes, CI/CD (GitHub Actions, Jenkins), AWS (EC2, S3, RDS, IAM, VPC, LB, CloudWatch), monitoring/logging/alerting, IaC (Terraform), hands-on Spring Boot + Angular deployment.

## Domain 15: Application Security *(Batch 11)*
- OWASP Top 10, secure coding, AuthN/Z, input validation, output encoding, SQLi, XSS, CSRF, SSRF, broken access control, misconfiguration, sensitive data exposure, dependency vulnerabilities, cryptography, hashing, encryption, TLS, secrets management, API & logging security, threat modeling, security testing, remediation.

## Domain 16: Engineering Practices *(Batch 11)*
- Clean code, SOLID, DRY, KISS, YAGNI, readability, maintainability, code reviews, refactoring, tech debt, logging, monitoring, debugging, profiling, performance optimization, documentation, API design, error handling, version control, release management, production support, RCA, incident management, reliability engineering.

## Domain 17: Six Real-World Projects *(Batch 12)*
1. Employee Management System (Spring Boot, JPA, PostgreSQL, Angular, Security, JWT)
2. Secure Banking Application
3. Full-Stack E-Commerce Application
4. Microservices Order Management (Gateway, User, Product, Order, Inventory, Payment, Notification + Kafka + Redis + PG)
5. Distributed Payment Processing
6. Multi-Tenant SaaS Application
- **28 mandatory sections per project** + architecture & ER SVGs + code + tests + Docker + CI/CD.

## Domain 18: Product-Company Interview Preparation *(Batch 13)*
- All 27 tracks from Core Java internals through Debugging, Code Review, Project Deep Dives, and Behavioral — every question with all **8 required sections** (Question, Evaluation, Fundamentals, Detailed Answer, Example, Follow-ups, Common Mistakes, SDE-2 Discussion).

## Domain 19: Revision & Assessment *(Batch 14)*
- 14 revision handbooks + quick references, comparisons, key diagrams, common mistakes, FAQs, coding exercises, cumulative assessments, mock interviews, debugging challenges, self-assessments.

---

## Cross-Cutting Modules
- [question-skills/](question-skills/README.md) — **Complete** (8 guides incl. DSA/Backend/DB clarification & 11 AI prompt templates)
- [coding-practice/](coding-practice/README.md) — **Initialized** (10 practice folders + mirrored `solutions/`, expanded alongside Batches 2–11)
- [assessments/](assessments/README.md) — **Initialized** (expanded in Batch 14)
- `assets/` — Verified SVG diagrams only (zero Mermaid)
