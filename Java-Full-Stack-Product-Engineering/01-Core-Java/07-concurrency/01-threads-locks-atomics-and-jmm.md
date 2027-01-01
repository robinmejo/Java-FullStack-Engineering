# Multithreading & Concurrency: Threads, Locks, Atomics, Deadlocks & JMM

## Learning Objectives
1. Distinguish **process vs. thread**, trace all 6 **`Thread.State`** transitions, and implement `Runnable` / `Callable`.
2. Explain **mutual exclusion, visibility, and ordering** using `synchronized`, `volatile`, `ReentrantLock`, and `Atomic*` (CAS).
3. Diagnose and prevent **race conditions, deadlocks, livelocks, and starvation**.
4. Apply **Java Memory Model (JMM) happens-before** guarantees accurately.

---

## 1. Process vs. Thread & Thread Lifecycle
- **Process:** Isolated OS address space, own JVM instance, own Heap/Metaspace.
- **Thread:** Lightweight execution unit inside a process; shares Heap/Metaspace, has its own **Stack** and **PC Register**.

![Java Thread Lifecycle](../../assets/java/thread-lifecycle.svg)

*Figure 1: All 6 states of `java.lang.Thread.State`. `RUNNABLE` covers both ready-to-run and actively running on a CPU core.*

- Prefer **`Runnable`** (no return value) or **`Callable<V>`** (returns value, may throw checked exceptions) over subclassing `Thread` directly — separates task from execution mechanism.

---

## 2. The Three Concurrency Hazards & Tools

| Problem | Meaning | Fix |
|---|---|---|
| **Atomicity** (lost update) | Read-modify-write (`count++` = read, add, write) interleaves across threads | `synchronized`, `ReentrantLock`, or `AtomicInteger` (CAS) |
| **Visibility** (stale read) | Thread B reads cached old value instead of Thread A's write | `volatile`, `synchronized` unlock/lock, `final` fields, `java.util.concurrent` |
| **Ordering** (reordering) | Compiler/CPU reorders independent statements | **Happens-before** edge (`volatile`, locks, `start`/`join`) |

### Java Memory Model — Happens-Before

![Java Memory Model Happens-Before](../../assets/java/jmm-happens-before.svg)

*Figure 2: A `volatile` write (or lock release) establishes a happens-before edge to a subsequent `volatile` read (or same-lock acquire), ensuring all prior writes become visible and cannot reorder across the boundary.*

> **Classic interview trap:** Declaring `private volatile int count = 0;` does **NOT** make `count++` thread-safe! Use `AtomicInteger.incrementAndGet()` (or `LongAdder` under very high write contention).

---

## 3. `synchronized` vs. `ReentrantLock` vs. `Atomic*`

| Feature | `synchronized` | `ReentrantLock` | `Atomic*` (CAS) |
|---|---|---|---|
| Lock release | Automatic (even on exception) | Manual `unlock()` in **`finally`!** | Lock-free (CPU CAS loop) |
| Try with timeout / interruptible? | ❌ No | ✅ `tryLock(timeout)`, `lockInterruptibly()` | N/A |
| Multiple wait queues (`Condition`) | ❌ Single `wait/notify` | ✅ `newCondition()` (e.g., `notFull`, `notEmpty`) | N/A |
| Fairness option | No | ✅ `new ReentrantLock(true)` (prevents starvation, lower throughput) | — |
| Virtual Thread pinning (JDK 21) | **Yes, if blocking I/O inside!** | ✅ **No pinning** | ✅ **No pinning** |

### Safe Lock-Free / Fine-Grained Example (Deadlock Prevention via Lock Ordering)
```java
public final class AccountTransfer {
    public static final class Account {
        final long id;
        long balanceCents; // guard with this account's monitor
        Account(long id, long balanceCents) { this.id = id; this.balanceCents = balanceCents; }
    }

    // ALWAYS lock lower id first to break circular-wait deadlock!
    public static void transfer(Account from, Account to, long amountCents) {
        if (from.id == to.id) throw new IllegalArgumentException("Same account");
        if (amountCents <= 0) throw new IllegalArgumentException("Positive amount required");

        Account first = from.id < to.id ? from : to;
        Account second = from.id < to.id ? to : from;

        synchronized (first) {
            synchronized (second) {
                if (from.balanceCents < amountCents) {
                    throw new IllegalStateException("Insufficient funds");
                }
                from.balanceCents -= amountCents;
                to.balanceCents += amountCents;
            }
        }
    }
}
```

---

## 4. Deadlock Conditions & Prevention
All **4 Coffman conditions** must hold simultaneously for deadlock:
1. Mutual exclusion · 2. Hold and wait · 3. No preemption · 4. **Circular wait**

Break **circular wait** via **consistent global lock ordering** (above) or use `tryLock(timeout)` with random backoff. Detect deadlocks live with `jcmd <pid> Thread.print`.

- **Starvation:** Low-priority or unlucky threads repeatedly denied CPU/locks (fix with bounded queues, fair locks when genuinely needed, keeping critical sections tiny).
- **Double-checked locking (Singleton):** Works **only** when the field is declared **`volatile`** (prevents another thread seeing a partially constructed object!). Even simpler: use an `enum` singleton or initialization-on-demand holder class.

## Self-Assessment
1. Why is `wait()` / `await()` **always** called inside a `while (!condition)` loop, never `if (!condition)`? *(Spurious wakeups + lost signal races!)*
2. Explain why double-checked locking fails without `volatile`.
