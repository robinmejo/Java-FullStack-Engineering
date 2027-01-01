# Coding Practice and Problem-Solving Mastery

The objective is to learn to reason, implement, test, debug, optimize, and explain independently—not to collect copied answers. Java is the primary language; SQL, TypeScript, and Angular are practiced where the work requires them.

## Practice Across the Engineering Lifecycle

| Area | Practice evidence |
|---|---|
| Core Java and OOP | Small programs, class models, invariants, and readable APIs |
| Collections and Java 8+ | Select structures from constraints; implement transformations |
| Exceptions and files | Safe resource handling, validation, and failure propagation |
| Concurrency | Demonstrate races, protect invariants, test deterministically |
| JDBC and SQL | Parameterized access, schema design, plans, and transactions |
| Spring and Spring Boot | Implement endpoints, services, persistence, validation, and errors |
| Spring Security | Authentication, authorization, and negative-path tests |
| REST and JPA | Contracts, pagination, transactions, and N+1 diagnosis |
| Microservices, Kafka, Redis | Idempotency, retries, state transitions, and duplicate handling |
| Patterns and LLD | Requirements-to-class design with tests and tradeoffs |
| Angular and TypeScript | Components, services, forms, RxJS, Signals, and tests |
| Full stack | User request from UI through API and persistence |
| Quality and debugging | Unit/integration tests, code review, profiling, root cause |
| System design implementation | Build a bounded slice and reason about scaling |

## Five Practice Levels

1. **Beginner:** syntax, variables, conditions, loops, methods, arrays, strings, and basic classes.
2. **Intermediate:** collections, OOP, hashing, sorting, exceptions, Streams, files, SQL, and REST.
3. **Advanced:** algorithms, recursion, DP, concurrency, advanced Java, complex SQL, Spring Boot, and patterns.
4. **Real-world engineering:** business rules, API, persistence, security, transactions, observability, tests, and debugging.
5. **Product-company:** SDE-2 problems, machine coding, LLD, optimization, concurrency, refactoring, and defended tradeoffs.

## Problem-Solving Workflow

Before coding:

1. Restate the problem in your own words.
2. Identify input, output, constraints, and required behavior.
3. Ask clarifying questions; write down the answers or assumptions.
4. Work through examples and edge cases manually.
5. Describe a straightforward correct solution.
6. Identify its bottleneck and choose a data structure.
7. State the optimized invariant and complexity.
8. Implement readable code only after explaining the approach.
9. Test normal, boundary, invalid, and failure cases.
10. Debug from evidence; then explain the final code and tradeoffs.

The [problem-solving workbook](PROBLEM-SOLVING-WORKBOOK.md) gives a reusable template and exercises. **Try each prompt before opening [solutions](SOLUTIONS.md).**

## Backend and Database Clarifying Questions

| Question | Why it matters | Implementation impact |
|---|---|---|
| Who may call this API and which records may they access? | Authentication is not object-level authorization | Security rules, ownership checks, and negative tests |
| What validates the input? | Syntax and business validity differ | DTO constraints, domain checks, error response |
| What happens when the record is missing? | Defines contract and caller recovery | 404, optional result, or idempotent behavior |
| Can a request be repeated? | Timeouts make duplicate submissions common | Idempotency key and stored outcome |
| Which writes must succeed together? | Defines consistency boundary | Database transaction or distributed state machine |
| What if a dependency times out after processing? | Timeout does not prove no side effect occurred | Reconciliation, idempotency, and retry policy |
| Are pagination and ordering required? | Prevents unbounded responses and unstable pages | Page limits, sort allowlist, stable key |
| What are traffic, latency, and availability targets? | Design depends on workload | Indexing, caching, capacity, and degradation |
| Which fields are unique or nullable? | Captures data invariants | Constraints and migration design |
| How are related records deleted? | Prevents orphaning or accidental data loss | Restrict, cascade, soft-delete, or retention policy |

## Make the Learner Explain

After implementing, close the solution and explain:

- why the selected data structure fits the input constraints;
- which class owns each business rule;
- why each method and annotation exists;
- why the query or transaction boundary is correct;
- what alternative was rejected and why;
- what would fail under concurrency or dependency outage.

Use the [independence rubric](DAILY-PRACTICE-TRACKER.md) to distinguish independent solving from solution-assisted completion.

## AI as a Tutor, Not an Autopilot

Each domain has a [`HOW-TO-ASK-BETTER-QUESTIONS.md`](../01-Core-Java/HOW-TO-ASK-BETTER-QUESTIONS.md) guide linked from the [topic index](../TOPIC-INDEX.md). Start with a hint-only request; ask for a solution only after recording your own attempt. Ask the AI to critique your reasoning and tests rather than replacing them.

## Suggested Weekly Cadence

| Day | Practice |
|---|---|
| 1 | Concept-based Java exercise and one DSA problem |
| 2 | SQL practice and query-plan explanation |
| 3 | Backend implementation task with unit tests |
| 4 | Angular component/service task with a component or HTTP test |
| 5 | Debugging or code review exercise |
| 6 | Machine-coding or LLD slice; explain design choices |
| 7 | Review mistakes, retry one previously failed problem from scratch |

Scale the daily duration to your schedule. Prefer consistency and an independent retry over problem-count targets.

## Coding Practice Materials

- [Problem-solving workbook](PROBLEM-SOLVING-WORKBOOK.md)
- [Coding practice catalog across domains](PRACTICE-CATALOG.md)
- [Solutions (open after attempting)](SOLUTIONS.md)
- [Code review and debugging drills](CODE-REVIEW-AND-DEBUGGING.md)
- [Daily practice tracker](DAILY-PRACTICE-TRACKER.md)
