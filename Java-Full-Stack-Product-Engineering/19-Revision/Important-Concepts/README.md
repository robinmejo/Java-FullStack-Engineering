# Important Concepts

## Java

- Primitive values and references have different assignment semantics.
- `equals`/`hashCode` form a collection key contract.
- HashMap is not thread-safe; ConcurrentHashMap does not make arbitrary multi-step workflows atomic.
- A `volatile` field does not make `count++` atomic.
- Reachability, not lexical scope, determines whether an object can be reclaimed.

```java
private final AtomicInteger count = new AtomicInteger();
int increment() { return count.incrementAndGet(); }
```

This is safe for one atomic counter update. A multi-field invariant needs a larger synchronization or transactional boundary.

## Spring

- IoC container owns bean creation and dependency resolution.
- Proxy-based advice can be bypassed by self-invocation.
- A transaction should represent one database unit of work.
- JPA persistence context tracks managed entity state.

## Database

- Indexes trade write/storage cost for read access paths.
- Isolation level and anomaly behavior are engine-specific.
- Query plan estimates should be compared with actual rows and parameters.

```sql
UPDATE inventory
SET quantity = quantity - :requested
WHERE product_id = :id AND quantity >= :requested;
```

An affected-row count of zero means the conditional invariant was not satisfied; the caller must not report a successful reservation.

## Distributed Systems

- A timeout does not prove an operation did not complete.
- Retrying side effects requires idempotency.
- At-least-once event delivery means duplicate handling matters.
- Eventual consistency requires explicit user-visible state and recovery.

## Angular

- Client-side guards are UX, not authorization.
- TypeScript types do not validate external JSON at runtime.
- RxJS operator choice defines cancellation and concurrency semantics.

```typescript
const result$ = query$.pipe(
  debounceTime(250),
  distinctUntilChanged(),
  switchMap(query => api.search(query))
);
```

`switchMap` is appropriate when newer search input replaces stale in-flight results, not for writes that all must complete.
