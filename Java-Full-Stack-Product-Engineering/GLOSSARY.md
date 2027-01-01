# Glossary

## A

**ACID:** Atomicity, consistency, isolation, and durability of database transactions.

**API Gateway:** A service entry point that routes and, where appropriate, authenticates, rate limits, transforms, or aggregates requests.

**Autoboxing:** Automatic conversion between primitive values and their wrapper classes.

## B

**Bean:** An object whose lifecycle and dependencies are managed by a Spring IoC container.

**Bounded context:** An independently defined domain boundary with explicit terminology and ownership.

**Backpressure:** A mechanism that prevents a producer or network component from overwhelming slower consumers.

## C

**Circuit breaker:** A fault-isolation mechanism that stops calls to a failing dependency until it recovers.

**CompletableFuture:** A Java asynchronous computation that can be composed and completed explicitly.

**CQRS:** Separation of read and write models where one model's structure better serves its purpose.

## D

**Dirty checking:** JPA/Hibernate tracking of managed entity changes so that they can be synchronized with the database.

**Distributed tracing:** Correlation of spans across services to show the path and timing of a request.

## E

**Eventual consistency:** A consistency model in which replicas or derived state converge after synchronization.

## I

**Idempotency:** The property that repeating an operation with the same logical key produces the same outcome rather than a duplicate side effect.

**Isolation level:** A transaction setting that controls visibility of concurrent transaction changes.

## J

**JIT compiler:** A JVM component that translates frequently executed bytecode into optimized native code.

**JPA:** Java Persistence API, a specification for object-relational persistence.

## L

**Lazy loading:** Deferring loading of associated data until the code accesses it.

**Low-level design:** A detailed class and interaction design that satisfies concrete requirements.

## M

**MVCC:** A concurrency mechanism that maintains multiple record versions for isolation and reads.

## O

**Observer:** A behavioral pattern where dependents react to changes emitted by a subject.

**Outbox:** A pattern that stores an outgoing event in the same database transaction as business data and publishes it reliably later.

## P

**Persistence context:** JPA-managed scope for entity identity and state.

**Saga:** A sequence of local transactions coordinated through events or commands to reach a distributed outcome.

## R

**RCA:** Root cause analysis, a structured investigation of incident causes and contributing factors.

## S

**SRE:** Site reliability engineering, focused on dependable systems through engineering practices.

**SOLID:** Five object-oriented design principles: SRP, OCP, LSP, ISP, and DIP.

## T

**Testcontainer:** A library that runs infrastructure dependencies in temporary containers for integration tests.
