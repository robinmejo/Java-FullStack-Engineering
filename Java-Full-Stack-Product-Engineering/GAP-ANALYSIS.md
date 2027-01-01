# Gap Analysis

This assessment is intentionally domain-neutral: five years of exposure is not assumed to represent mastery.

## Concepts to Assess Immediately

| Area | Evidence of readiness | Likely gap if evidence is weak |
|---|---|---|
| Java OOP | Model a system with interfaces, composition, and SOLID | API and class-design correctness |
| Collections | Explain HashMap, collision, iteration, and concurrency tradeoffs | Hidden bugs and performance mistakes |
| JVM | Explain bytecode, heap/metaspace, GC, and memory leaks | Production incident diagnosis |
| Concurrency | Implement synchronization and executors without races | Data races and deadlocks |
| SQL | Explain plans, indexes, joins, and isolation | Slow queries and transaction defects |
| Spring | Explain bean lifecycle and proxy behavior | Runtime configuration surprises |
| JPA | Explain persistence context and transaction boundaries | N+1 queries and dirty writes |
| Security | Explain security filter chain and authorization levels | Broken access control |
| Angular | Explain change detection and RxJS lifecycles | Memory leaks and UI inconsistency |
| System design | State requirements, estimate, and defend tradeoffs | Design that ignores operational risks |

## Revision Priorities

1. Java fundamentals and collections
2. HashMap, JVM, exceptions, concurrency
3. SQL, indexing, transactions
4. Spring DI, proxies, bean lifecycle
5. JPA N+1, lazy loading, transaction propagation
6. Spring Security request flow
7. Angular HTTP, RxJS subscriptions, Signals, change detection
8. DSA patterns and implementation explanations

## Advanced Gaps Common for Service-Engineering Backgrounds

- Writing unambiguous product requirements
- Capacity estimation
- Designing for availability and degradation
- Idempotency and distributed consistency
- Event-driven failures and duplicate delivery
- Threat modeling
- Debugging with logs, metrics, traces, and profiles
- Ownership of delivery and production support
- Explaining tradeoffs instead of only implementations

## Self-Assessment Procedure

For every topic:

1. Define it in plain language.
2. Explain why it exists.
3. Explain the internal mechanism.
4. Implement a working example.
5. Test normal and failure paths.
6. Compare alternatives.
7. Explain production and performance consequences.
8. Answer an interview follow-up.

