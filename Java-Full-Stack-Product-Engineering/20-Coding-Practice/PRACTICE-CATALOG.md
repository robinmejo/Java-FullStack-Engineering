# Coding Practice Catalog

Use the [problem-solving workbook](PROBLEM-SOLVING-WORKBOOK.md) for the full exercise format. For each attempt, record evidence in the [daily tracker](DAILY-PRACTICE-TRACKER.md). Keep solution code separate from the prompt until you have attempted it.

| Domain | Level | Practice task | Evidence to produce |
|---|---|---|---|
| Core Java | Beginner | Parse a line of input, validate it, and classify values | Tests for blank, malformed, and valid input |
| Object-oriented programming | Intermediate | Model a notification sender with replaceable delivery strategies | Responsibilities, interface, and substitution test |
| Collections | Intermediate | Implement an LRU cache with map plus linked ordering | Invariant tests and complexity explanation |
| Java 8+ / Streams | Intermediate | Group orders by status and calculate totals | Stream pipeline plus imperative comparison |
| Exception handling | Intermediate | Translate a provider failure into a domain error without losing cause | Tests for propagation and error mapping |
| File handling | Beginner / Intermediate | Process a large text file line by line and close resources safely | Resource-safe implementation and malformed-line policy |
| Multithreading / concurrency | Advanced | Implement a thread-safe counter and then a bounded task executor | Deterministic concurrent test and overload behavior |
| JDBC | Intermediate | Implement parameterized employee lookup and insert with transaction rollback | Prepared statement, resource closure, and integration test |
| SQL | Intermediate / Advanced | Return top salary ranks per department including ties | Schema, sample rows, SQL, expected result, and plan discussion |
| Spring Framework | Advanced | Configure a service through constructor injection and verify bean wiring | Context test and dependency diagram |
| Spring Boot | Real-world | Add validated employee creation endpoint with stable error responses | Controller, service, repository test coverage |
| Spring Security | Real-world | Enforce employee read permission plus tenant ownership | Positive and cross-tenant denial tests |
| REST API development | Real-world | Design a paginated, sortable search API | Contract, sort allowlist, error and validation tests |
| JPA / Hibernate | Advanced | Fix an N+1 page without breaking pagination | SQL count, fetch strategy, and integration test |
| Microservices | Advanced | Implement idempotent order submission around a timeout-prone dependency | State transitions, retry behavior, and recovery test |
| Kafka | Advanced | Write a consumer that safely handles duplicate events | Idempotency key, offset policy, and replay test |
| Redis | Intermediate / Advanced | Add cache-aside reads with bounded TTL and invalidation | Stale-data discussion, failure fallback, metrics |
| Design patterns | Intermediate | Replace conditional provider selection with Strategy only if justified | Before/after design and complexity tradeoff |
| LLD | Product-company | Implement a parking-lot allocation slice | Requirements, classes, concurrency, tests, and tradeoffs |
| Angular / TypeScript | Intermediate | Build a typed search form using cancellation and explicit request states | Component, service, template, and tests |
| Full-stack development | Real-world | Implement employee search from UI to PostgreSQL | Request trace, authorization, API contract, tests |
| Testing | Intermediate | Create unit, MVC, repository, and API integration tests for one feature | State what each test proves and does not prove |
| Debugging | Real-world | Diagnose a regression from a failing test, logs, and recent diff | Reproduction, hypothesis, evidence, smallest fix |
| System design implementation | Product-company | Implement a token-bucket rate limiter for one process | Concurrency test, clock strategy, limits, and distributed caveat |
| Code review / refactoring | Advanced | Refactor duplicate validation while preserving API behavior | Baseline tests, focused diff, compatibility explanation |

## Level Progression

For a topic, progress through the levels rather than jumping to the hardest task:

1. **Beginner:** implement small deterministic behavior with explicit input/output.
2. **Intermediate:** use collections, classes, I/O, SQL, or a simple HTTP contract.
3. **Advanced:** introduce complexity, concurrency, persistence, or failure semantics.
4. **Real-world:** add requirements, security, observability, tests, deployment, and recovery.
5. **Product-company:** time-box a complete solution, narrate reasoning, defend tradeoffs, and handle follow-ups.

## Completion Rule

A task is not complete because code compiles. Include behavior tests, edge cases, failure tests where applicable, and a short explanation of the design choices.
