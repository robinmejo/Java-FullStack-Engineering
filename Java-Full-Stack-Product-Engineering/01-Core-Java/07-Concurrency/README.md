# Java Concurrency

## Learning Objectives

- Explain threads, memory visibility, synchronization, locks, atomics, and thread pools.
- Detect races, deadlocks, starvation, and liveness issues.
- Use `CompletableFuture` and virtual threads appropriately.
- Build thread-safe components for production.

## Thread vs Process

A process has a separate execution and memory context. Threads share process memory but have independent stacks and execution state.

## Synchronization

`synchronized` provides mutual exclusion and memory visibility for a monitor.

```java
public final class Counter {
    private int value;

    public synchronized void increment() {
        value++;
    }

    public synchronized int value() {
        return value;
    }
}
```

This protects the compound read-modify-write operation but can become a bottleneck.

## Atomic Classes

```java
private final AtomicInteger value = new AtomicInteger();

value.incrementAndGet();
```

Atomics are useful for independent counters and state transitions. They do not make multiple operations in a business workflow atomic.

## Java Memory Model

Shared ordinary fields are not automatically visible in a predictable order. `volatile`, `synchronized`, `Lock`, `Atomic*`, and safe publication mechanisms provide required visibility and ordering.

## Deadlock

A deadlock occurs when threads hold resources while waiting for resources held by others. Prevent it with lock ordering, try-lock timeout, reducing lock scope, or eliminating nested locks.

## Thread Pools

```java
ExecutorService executor =
    Executors.newFixedThreadPool(8);
```

The pool should match blocking and CPU characteristics. An unbounded queue can hide overload. A fixed pool can be rejected at the boundary or use bounded queues and a rejection policy.

Shut down executors and wait for tasks in application lifecycle code where required.

## CompletableFuture

```java
CompletableFuture<User> userFuture = userService.findAsync(id);
CompletableFuture<List<Order>> ordersFuture = orderService.findAsync(id);

CompletableFuture.allOf(userFuture, ordersFuture)
    .join();
```

Join after other work that does not depend on the futures. Propagate failures and never block an event loop or limited I/O pool when avoidable.

## Virtual Threads

Virtual threads reduce cost and code complexity for blocking I/O when the whole JDK and dependency stack supports them. They do not remove downstream database capacity limits.

## Common Mistakes

- Starting threads per request.
- Using `volatile` for compound operations.
- Sharing mutable collections.
- Catching interruption and continuing.
- Using sleep to test synchronization.
- Assuming a thread pool's queue is infinite capacity.

## Hands-On Exercises

1. Fix a race in a bank balance update.
2. Build two lock-ordering strategies for deadlock prevention.
3. Implement a bounded task queue with rejection handling.
4. Compose two independent async calls and handle partial failure.
