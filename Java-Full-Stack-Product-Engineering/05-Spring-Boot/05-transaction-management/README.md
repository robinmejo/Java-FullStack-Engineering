# Transaction Management (`@Transactional` Internals & Pitfalls)

## 1. How `@Transactional` Works
Spring wraps the bean in a **CGLIB/JDK proxy**. On entry, `TransactionInterceptor` calls `PlatformTransactionManager` to borrow a JDBC connection from HikariCP, set `autoCommit = false`, bind it to a `ThreadLocal`, invoke your method, and **commit** (or **rollback**) on exit.

## 2. Propagation Modes (Know the Top 4!)

| Propagation | Behavior If Caller Already Has Tx | Behavior If No Tx Exists | Classic Use |
|---|---|---|---|
| **`REQUIRED`** *(default)* | Joins existing tx | Starts a new tx | Standard service methods |
| **`REQUIRES_NEW`** | **Suspends** outer tx, opens a **2nd independent DB connection**, commits independently! | Starts a new tx | Immutable audit log that must persist even if business tx rolls back *(watch pool exhaustion!)* |
| **`MANDATORY`** | Joins existing tx | Throws exception | Enforces helper must never run outside tx |
| **`SUPPORTS`** | Joins existing tx | Runs non-transactionally | Optional read helper |

## 3. Rollback Rules (Huge Interview Trap!)
- **Default:** Rolls back ONLY on unchecked **`RuntimeException`** and **`Error`** — does **NOT** roll back on checked `Exception` (e.g., `IOException`, custom checked exception)!
- Fix when needed: `@Transactional(rollbackFor = Exception.class)`.
- **Swallowing trap:** If you `try { repo.save(...); } catch (RuntimeException e) { log.error(...); }` inside a `@Transactional` method, the proxy never sees the exception — **partial data commits!**
- **Read-only hint:** `@Transactional(readOnly = true)` skips Hibernate dirty-checking snapshot cost and signals read-only intent (great for read endpoints & read-replica routing!).

## 4. The 4 Classic `@Transactional` Bugs
1. **Self-invocation:** `this.innerRequiresNew()` bypasses the Spring proxy completely → runs inside outer tx (or no tx!). *Fix:* move to a separate `@Service` bean.
2. **Non-public / `final` method:** Ignored silently by Spring AOP proxies!
3. **External HTTP / Kafka call inside `@Transactional`:** Holds a pooled PostgreSQL connection idle for 2–30 seconds → instant HikariCP starvation outage! *Fix:* execute DB commit first, then call external API (or use Transactional Outbox).
4. **Distributed transactions across microservices:** One `@Transactional` covers **one database only**! Never rely on brittle XA/2PC across services — use **Saga + Transactional Outbox + Idempotency** (Domain 07).
