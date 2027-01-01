# Problem DBG-01: Five Real Production Bugs (Java, SQL, Spring, Security & Angular)

- **Difficulty:** Real-World / SDE-2 Debugging Interview
- **Instructions:** For each snippet below, identify **(a) the exact bug**, **(b) the production failure**, and **(c) the clean fix + guardrail test** — *before* opening the solution!

1. **Java:** `Map<Integer, String>` with key `BigDecimal("1.0")` lookup using `new BigDecimal("1.00")` returns `null`.
2. **SQL (PG):** `SELECT id FROM users WHERE id NOT IN (SELECT owner_id FROM tasks);` returns **0 rows** when one task has `owner_id = NULL`.
3. **Spring:** `@Service` calls `this.saveAuditLog()` annotated `@Transactional(REQUIRES_NEW)` inside a failing `@Transactional` method — audit row vanishes!
4. **Security:** `GET /api/v1/invoices/{id}` checks `@PreAuthorize("hasRole('USER')")` — any logged-in user can read every other customer's invoice by incrementing `id`!
5. **Angular:** Component uses `ChangeDetectionStrategy.OnPush`; after `this.items.push(created)`, the list on screen refuses to update!

---
> When done diagnosing independently: [Solution DBG-01](../solutions/debugging/01-five-production-bugs-solution.md)
