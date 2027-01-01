# How to Review Code Constructively

## Why Code Reviews Matter
Code reviews catch correctness, security, and design flaws *before* users hit them — and spread system knowledge across the team.

---

## Priority-Ordered Review Checklist

### 1. Correctness & Edge Cases (Blocking)
- [ ] Does the code actually solve the ticket/acceptance criteria?
- [ ] Handles `null`, empty collections, duplicates, boundary dates/DST, UTC timezones?
- [ ] Uses `BigDecimal` (or integer minor units) for currency — never `float`/`double`?
- [ ] Checks integer overflow (`long` vs `int`) on counts, totals, and IDs?

### 2. Security & Privacy (Blocking)
- [ ] AuthZ enforced *per resource / tenant* (prevents IDOR)?
- [ ] Parameterized queries everywhere (no string-concatenated SQL or dynamic `ORDER BY` without allowlist)?
- [ ] No raw HTML injection / unsafe Angular bypasses (`bypassSecurityTrustHtml`)?
- [ ] No secrets, tokens, passwords, or PII in code, tests, URLs, or logs?

### 3. Transactions, Data & Concurrency (Blocking)
- [ ] `@Transactional` boundaries minimal — **no external HTTP/Kafka calls inside open DB transactions**?
- [ ] Checked for self-invocation, N+1 queries, missing pagination bounds, and missing indexes?
- [ ] Concurrent writes guarded (`@Version` optimistic lock, atomic SQL update, or deterministic lock ordering)?
- [ ] Retryable endpoints protected by idempotency keys / unique constraints?
- [ ] DB migration backward-compatible with running old pods (Expand-and-Contract)?

### 4. Resilience & Error Handling (High)
- [ ] External clients have explicit **connect + read timeouts**?
- [ ] No swallowed exceptions (`catch (Exception e) {}`) or leaking stack traces to API callers?
- [ ] Consistent error status codes (`400`, `401`, `403`, `404`, `409`, `422`, `429`, `503`)?

### 5. Frontend (Angular & TypeScript)
- [ ] Strict types (no lazy `any` hiding contract mismatches)?
- [ ] RxJS subscriptions cleaned up (`takeUntilDestroyed`, `async` pipe) — no leaks?
- [ ] Loading, empty, and error states rendered cleanly in UI?
- [ ] No side effects inside template expressions or getters?

### 6. Maintainability & Tests
- [ ] Minimal, cohesive functions; clear domain names; avoids premature over-abstraction?
- [ ] Unit + integration tests verify **behavior and failure paths**, not just line coverage?
- [ ] Formatting/style handled by automation, **not** nitpicked manually?

---

## Constructive Comment Templates

| Label | When to Use | Example |
|---|---|---|
| `blocking:` | Bug, security flaw, data loss, outage risk | *"blocking: Missing tenant filter lets org A read org B's invoice by ID. Add `AND tenant_id = :tenantId` and a negative integration test."* |
| `suggestion:` | Meaningful clarity/perf improvement | *"suggestion: Converting this `List.contains` loop to a `Set` turns lookup from `O(n²)` to `O(n)`."* |
| `question:` | Genuine confusion or missing context | *"question: Is there a reason we swallow `FeignException` here instead of letting the retry handler see it?"* |
| `nit:` | Minor polish, safe to ignore | *"nit: Rename `data` to `activeEmployees` for readability."* |
| `praise:` | Reinforce great engineering! | *"praise: Love the Testcontainers concurrency test proving no double-debit happens."* |
