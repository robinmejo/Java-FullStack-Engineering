# Problem CON-01: Thread-Safe Bounded Blocking Queue (Producer-Consumer)

- **Difficulty:** Advanced / SDE-2 Concurrency Classic
- **Concepts Tested:** `ReentrantLock`, `Condition` (`notFull`/`notEmpty`), circular buffer, spurious wakeups, interrupt handling, Virtual Thread safety
- **Prerequisite:** [Threads, Locks, Atomics & JMM](../../01-Core-Java/07-concurrency/01-threads-locks-atomics-and-jmm.md)

## Problem Statement
Implement a generic `BoundedQueue<T>` with fixed positive `capacity`:
- `void put(T item) throws InterruptedException` — blocks when full until space opens.
- `T take() throws InterruptedException` — blocks when empty until an item arrives.
- `int size()` — thread-safe current count.

*Do not simply delegate to `ArrayBlockingQueue` — build it using `ReentrantLock` + two `Condition`s + circular array!*

## Constraints
- `capacity >= 1`, `item != null`.
- Must support multiple concurrent producers **and** multiple concurrent consumers with zero lost items, zero duplicates, and zero deadlocks.
- Must be interruptible and avoid pinning Virtual Threads (`ReentrantLock` over `synchronized`).

## Progressive Hints
- **Hint 1:** Maintain `Object[] buffer`, `head`, `tail`, and `count` (wrap with `(idx + 1) % buffer.length`).
- **Hint 2:** Always check `while (count == buffer.length)` and `while (count == 0)` — **never `if`!** (Spurious wakeups + competing threads!)
- **Hint 3:** Use **two separate `Condition`s** (`notFull` and `notEmpty`) so a producer wakes a consumer, not another blocked producer.

---
> When finished attempting independently, compare with: [Solution CON-01](../solutions/concurrency/01-bounded-queue-solution.md)
