# Solution CON-01: Thread-Safe Bounded Blocking Queue

- **Difficulty:** Advanced / SDE-2 Concurrency Classic
- **Problem:** [01-bounded-blocking-queue-and-deadlock-fix.md](../../concurrency/01-bounded-blocking-queue-and-deadlock-fix.md)
- **Executable Java 21 Code:** [BoundedQueueSolution.java](BoundedQueueSolution.java) *(compiled & tested with JDK 21 using 4 producers + 4 consumers on Virtual Threads)*

## Why This Design Is Production-Sound
1. **`while`, never `if`:** Protects against both **spurious wakeups** and another producer/consumer stealing the slot/item between `signal()` and re-acquiring the lock.
2. **Two `Condition`s (`notFull`, `notEmpty`):** Calling `notEmpty.signal()` wakes *only a waiting consumer*, eliminating wasted wakeups (`notifyAll()` thundering herd on `synchronized`).
3. **`lock.lockInterruptibly()`:** Allows graceful shutdown/cancellation even when blocked waiting for lock acquisition.
4. **`buffer[head] = null;` on `take()`:** Prevents **loitering object references** in the circular array (classic hidden memory leak!).
5. **`ReentrantLock` over `synchronized`:** Avoids pinning Virtual Threads on JDK 21.

## Complexity & Trade-Offs
- **Time:** `O(1)` per `put`/`take`/`size`.
- **Space:** `O(capacity)` fixed upfront (prevents unbounded heap growth / backpressure!).
- **Follow-ups:**
  - Add timed `offer(item, timeout, unit)` / `poll(timeout, unit)` using `awaitNanos(nanos)`.
  - High-contention optimization: JDK's `LinkedBlockingQueue` uses **two separate locks** (`putLock` and `takeLock`) so producers and consumers proceed in parallel!
