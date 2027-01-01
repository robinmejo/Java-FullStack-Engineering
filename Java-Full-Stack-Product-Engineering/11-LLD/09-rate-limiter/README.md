# LLD 09 — Rate Limiter

1. **Requirements:** Allow/deny requests per client key (userId, IP, API key); support interchangeable algorithms (**Token Bucket**, **Sliding Window Counter**, **Fixed Window**); thread-safe; testable without `Thread.sleep()`.
2. **Assumptions:** Single-JVM in-memory design first; injectable `Clock` interface for instant deterministic unit tests.
3. **Entities & Responsibilities:** `RateLimiter` interface (`allow(String key)`), `TokenBucketLimiter`, `SlidingWindowCounterLimiter`, `Clock`, `RateLimitFilter`.
4. **Relationships:** `RateLimitFilter` depends solely on `RateLimiter`; limiters depend on `Clock`.
5. **Pattern Selection:** **Strategy** (`RateLimiter` algorithms), **Dependency Inversion** (`Clock`).
6. **UML Class Diagram:**
   ![Rate Limiter UML](../../assets/lld/09-rate-limiter-uml.svg)
7. **Algorithms Compared:** Token Bucket (burst-friendly API standard), Leaky Bucket (smooth outflow), Fixed Window (2× boundary burst bug), Sliding Window Counter (`O(1)` memory, smooth boundary).
8. **Execution Flow:** Refill tokens elapsed since `lastRefillMs` capped at `capacity` → if `tokens >= 1.0`, decrement & return `true`, else `false` (`429 Too Many Requests` + `Retry-After`).
9. **Testing:** Burst up to capacity succeeds, next call fails; advance fake `Clock` by exact refill interval → next call succeeds. *(Verified in `LldCoreSystemsSuite.java`!)*
10. **Concurrency:** Lock **per-bucket** (`synchronized (bucket)`), never globally across all clients!
11. **Trade-Offs:** Stale inactive client keys must be evicted (TTL/LRU) or the map leaks memory!
12. **Interview Discussion & Follow-Ups:** Multi-node scaling → **Redis + Lua atomic script** (see HLD 13!). Fail-open vs. fail-closed if Redis goes down.
