# Multithreading

See [Concurrency](../07-Concurrency/README.md) for broader concurrency concepts.

## Thread Lifecycle

A thread progresses through states such as NEW, RUNNABLE, BLOCKED, WAITING, TIMED_WAITING, and TERMINATED. `RUNNABLE` includes both executing and ready-to-run threads.

## Creating Work

Prefer submitting tasks to an `ExecutorService` instead of constructing a thread per operation:

```java
try (ExecutorService executor = Executors.newFixedThreadPool(4)) {
    Future<Integer> result = executor.submit(() -> calculate());
    System.out.println(result.get());
}
```

`ExecutorService` implements `AutoCloseable` starting with JDK 19. For earlier targets, shut it down in `finally` and wait for termination as appropriate. Handle interruption, task exceptions, queue capacity, and shutdown policy explicitly.

## Synchronization and Visibility

- `synchronized` protects a critical section and establishes visibility.
- `volatile` provides visibility and ordering for a field, not atomic compound updates.
- Atomic classes support atomic operations on individual values.
- Locks provide timed and interruptible acquisition options.

## Liveness Hazards

- **Race condition:** outcome depends on unsynchronized timing.
- **Deadlock:** threads wait cyclically for locks.
- **Starvation:** a thread repeatedly fails to obtain resources.
- **Livelock:** threads make activity but no useful progress.

## Testing

Do not use arbitrary `Thread.sleep` as proof of correctness. Use latches, barriers, futures, or other synchronization primitives to control test ordering.

## Exercises

1. Demonstrate a lost update, then protect it.
2. Create a deadlock and resolve it with lock ordering.
3. Use a bounded executor and assert rejection under overload.
4. Write a deterministic test with `CountDownLatch`.
