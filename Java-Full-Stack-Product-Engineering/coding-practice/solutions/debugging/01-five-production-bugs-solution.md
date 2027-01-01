# Solution DBG-01: Five Real Production Bugs

- **Problem:** [01-five-production-bugs.md](../../debugging/01-five-production-bugs.md)

1. **`BigDecimal` in `HashMap`:** `BigDecimal.equals()` & `hashCode()` include **scale** (`1.0 != 1.00`!). *Fix:* normalize with `.stripTrailingZeros()` or fixed scale (or use `long` minor units!).
2. **SQL `NOT IN` + `NULL`:** Three-valued SQL logic makes `x NOT IN (1, NULL)` evaluate to `UNKNOWN` for every row! *Fix:* always use **`NOT EXISTS`**.
3. **Spring `@Transactional` self-invocation:** Calling `this.saveAuditLog()` bypasses the CGLIB proxy completely. *Fix:* extract into a separate `AuditLogService` bean (or use an outbox).
4. **Broken Object-Level Auth (IDOR):** Role check alone doesn't verify ownership! *Fix:* scope query `WHERE id = :id AND owner_id = :currentUserId` (and tenant ID!) + add negative integration test returning `403`/`404`.
5. **Angular `OnPush` mutation:** `push()` mutates the array in place keeping the exact same object reference, so `OnPush` skips checking. *Fix:* immutable update `this.items.update(list => [...list, created])` (Signals!).
