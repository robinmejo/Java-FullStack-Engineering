# Thread Pools, `ExecutorService`, `CompletableFuture`, `ForkJoinPool` & Virtual Threads

## Learning Objectives
1. Configure **bounded `ThreadPoolExecutor` pools** safely (never blindly trust `Executors.newFixedThreadPool` / `newCachedThreadPool` in prod!).
2. Compose non-blocking async workflows cleanly with **`CompletableFuture`** — including timeouts and error recovery.
3. Apply **JDK 21 Virtual Threads** properly (and avoid pinning & pooling anti-patterns).

---

## 1. Why `Executors` Convenience Factories Bite Production
| Factory | Hidden Danger |
|---|---|
| `newFixedThreadPool(n)` | Uses **unbounded `LinkedBlockingQueue`** (`Integer.MAX_VALUE`) → memory grows until OOM under slow downstream! |
| `newCachedThreadPool()` | Spawns **unlimited threads** (`Integer.MAX_VALUE`) → thread exhaustion / OOM under traffic spike! |
| **Safe explicit `ThreadPoolExecutor`** | Bounded queue + named threads + explicit `RejectedExecutionHandler` (`CallerRunsPolicy` for backpressure or `AbortPolicy` → HTTP 429/503) |

**Pool sizing intuition:**
- **CPU-bound tasks:** `core ≈ Runtime.getRuntime().availableProcessors()` (or `+1`). Adding 100 threads only increases context switching.
- **Blocking I/O-bound platform pools:** `cores × (1 + waitTime / computeTime)` — *and benchmark under load*, or consider **Virtual Threads** (JDK 21) instead!

---

## 2. `CompletableFuture` (Enterprise Fan-Out With Timeout & Fallback)

```java
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class ProfileAggregator {
    public record Profile(String user, String ordersSummary, String recommendations) {}

    private final ExecutorService ioPool = Executors.newVirtualThreadPerTaskExecutor();

    public Profile loadProfile(long userId) {
        CompletableFuture<String> userF = CompletableFuture
                .supplyAsync(() -> fetchUser(userId), ioPool)
                .orTimeout(2, TimeUnit.SECONDS);

        CompletableFuture<String> ordersF = CompletableFuture
                .supplyAsync(() -> fetchOrders(userId), ioPool)
                .completeOnTimeout("Orders unavailable", 2, TimeUnit.SECONDS)
                .exceptionally(ex -> "Orders fallback");

        CompletableFuture<String> recsF = CompletableFuture
                .supplyAsync(() -> fetchRecommendations(userId), ioPool)
                .completeOnTimeout("Default picks", 1, TimeUnit.SECONDS)
                .exceptionally(ex -> "Default picks");

        return userF.thenCombine(ordersF, (u, o) -> new String[]{u, o})
                .thenCombine(recsF, (pair, r) -> new Profile(pair[0], pair[1], r))
                .join();
    }

    private String fetchUser(long id) { return "User-" + id; }
    private String fetchOrders(long id) { return "3 recent orders"; }
    private String fetchRecommendations(long id) { return "Top 5 items"; }
}
```
> **Watch out:** Always pass an **explicit executor** (`supplyAsync(fn, myPool)`)! Omitting it runs on `ForkJoinPool.commonPool()`, which is shared globally across parallel streams and async tasks — one slow HTTP call can freeze the entire JVM!

---

## 3. `ForkJoinPool` & Work-Stealing
Used by `parallelStream()` and recursive divide-and-conquer (`RecursiveTask`). Each worker thread owns a **deque** — finishes its own tasks LIFO (cache-warm) and **steals** older tasks from busy workers' tails FIFO to balance load.

---

## 4. Virtual Threads (JDK 21 LTS — Project Loom)

![Platform Threads vs Virtual Threads](../../assets/java/virtual-threads-vs-platform.svg)

*Figure 1: Virtual threads unmount from carrier OS threads during blocking I/O, enabling tens of thousands of simple sequential blocking requests without reactive callback complexity.*

### Rules for Virtual Threads in JDK 21
1. **Never pool them!** Create one per task (`Executors.newVirtualThreadPerTaskExecutor()` or Spring Boot `spring.threads.virtual.enabled=true`).
2. **Use `Semaphore` to rate-limit downstream DB/API concurrency** (since virtual threads won't naturally cap concurrent DB connections!).
3. **Avoid `synchronized` around blocking I/O in JDK 21** — it pins the virtual thread to its carrier OS thread (detect with `-Djdk.tracePinnedThreads=full`). Replace with `ReentrantLock` (note: resolved in JDK 24 JEP 491).
4. **Watch `ThreadLocal` allocations:** With 100,000 virtual threads, heavy `ThreadLocal` buffers multiply memory massively!

## Self-Assessment
1. What is the difference between `thenApply` vs `thenCompose` in `CompletableFuture`? *(Hint: `map` vs `flatMap`!)*
2. Why don't Virtual Threads make a single-threaded CPU-heavy prime-number loop run any faster?
