# Solution SB-01: Fixing N+1, Self-Invocation, Pool Starvation & Lost Updates

- **Problem:** [01-fix-n-plus-1-and-tx.md](../../spring-boot/01-fix-n-plus-1-and-tx.md)

## Root Causes & Exact Fixes
1. **N+1 Queries → DTO Projection:**
   ```java
   @Query("""
       SELECT new com.acme.dto.EmployeeResponse(e.id, e.fullName, e.email, d.name)
       FROM Employee e
       JOIN e.department d
       WHERE (:search IS NULL OR LOWER(e.fullName) LIKE LOWER(CONCAT('%', :search, '%')))
       """)
   Page<EmployeeResponse> search(@Param("search") String search, Pageable pageable);
   ```
   *(1 SQL query for rows + 1 count query — zero lazy loading, pagination-safe!)*
2. **Self-Invocation (`REQUIRES_NEW` ignored) → Extract `AuditLogService`:**
   Move `writeAuditLog(...)` into its own `@Service` bean so `EmployeeTransferService` invokes it through the Spring AOP proxy. *(Caution: `REQUIRES_NEW` borrows a 2nd DB connection while holding the 1st — keep pool sizing in mind or prefer writing audit in the same tx unless failed-attempt logs are explicitly required!)*
3. **HTTP Call Inside `@Transactional` → Transactional Outbox (or after-commit):**
   Save an `outbox_events` row atomically inside `transfer()` — zero HTTP latency inside the DB transaction! A background relay/Kafka publisher sends the payroll notification reliably with retries.
4. **Concurrent Overwrite → `@Version` Optimistic Locking:**
   Add `@Version private Long version;` on `Employee`; handle `ObjectOptimisticLockingFailureException` in `@RestControllerAdvice` returning HTTP `409 Conflict` with a clear retry message.

## Verification Strategy
- Assert exact Hibernate SQL statement count (`datasource-proxy` / Hibernate statistics) = 2 queries total on paginated list (no N+1!).
- Testcontainers PostgreSQL test proving two concurrent threads transferring the same employee yield **1 success (`200`) and 1 conflict (`409`)**.
