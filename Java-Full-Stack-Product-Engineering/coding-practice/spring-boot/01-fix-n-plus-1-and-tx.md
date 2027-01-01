# Problem SB-01: Fix N+1 Queries, Self-Invocation & Hikari Starvation in Employee Transfer

- **Difficulty:** Real-World Engineering / SDE-2 Spring Boot Debugging
- **Concepts Tested:** JPA N+1 fix, `@Transactional` proxy self-invocation, external HTTP timeout outside tx, optimistic locking `@Version`, audit logging
- **Prerequisite:** [JPA & Hibernate](../../05-Spring-Boot/04-jpa-and-hibernate/README.md) & [Transactions](../../05-Spring-Boot/05-transaction-management/README.md)

## Problem Statement
You inherit `EmployeeTransferService` with **four hidden production bugs**:
1. Listing 50 employees with their department name executes **51 SQL queries**.
2. `transfer()` calls `this.writeAuditLog(...)` marked `@Transactional(REQUIRES_NEW)`, expecting the audit row to survive even if the transfer throws — **it disappears!**
3. Inside `@Transactional transfer()`, it calls `payrollClient.notifyTransfer(...)` over HTTP with no timeout — **HikariCP pool exhausts under slowdown!**
4. Two HR admins transferring the same employee concurrently silently overwrite each other.

Design the exact root-cause fix and verification tests for all 4 bugs.

## Progressive Hints
- **Hint 1:** DTO projection or `JOIN FETCH` eliminates N+1 (prefer DTO projection when paginating!).
- **Hint 2:** Proxy advice requires an **external bean call** — extract `AuditLogService`!
- **Hint 3:** Commit DB changes first, then notify payroll (or write to an **outbox table** inside the same DB transaction!).
- **Hint 4:** Add `@Version private Long version;` to `Employee` and map `ObjectOptimisticLockingFailureException` → `409 Conflict`.

---
> When done designing independently: [Solution SB-01](../solutions/spring-boot/01-fix-n-plus-1-and-tx-solution.md)
