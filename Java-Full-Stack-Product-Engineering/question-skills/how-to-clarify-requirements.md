# How to Clarify Requirements (DSA, Backend & Database)

> Silent assumptions cause more failed interviews and production bugs than syntax mistakes. Ask **targeted, high-leverage questions** up front — never dump a robotic 20-question checklist without listening to the answer.

---

## 1. DSA Requirement Clarification Checklist

Before coding any algorithmic problem, confirm:

| Dimension | Questions to Ask | Why It Changes the Solution |
|---|---|---|
| **Empty / null input** | Can the array/string/list be empty or `null`? Single element? | Changes base cases and return value (`0`, `-1`, `[]`, exception) |
| **Negative / zero values** | Can numbers be negative or zero? Floating point? | **Huge!** Sliding window fails with negatives (needs prefix sum + HashMap); Dijkstra fails with negative weights |
| **Duplicates** | Are elements guaranteed unique or can duplicates exist? | Changes HashMap vs HashSet, binary search bounds, deduplication in k-Sum/backtracking |
| **Ordering** | Is the input sorted or unsorted? | Unlocks two pointers / binary search (`O(n)` / `O(log n)`) vs sorting (`O(n log n)`) or hashing |
| **Maximum size / constraints** | What is `n`, value range, and memory limit? | Guides time target (`n ≤ 20` → backtracking; `n ≤ 10^5` → `O(n log n)`/`O(n)`) and `int` vs `long` overflow |
| **Mutation allowed?** | May I modify the input array/list in place? | Affects `O(1)` extra space vs copying |
| **No-result / tie-breaking** | What to return if no valid answer exists? If multiple answers tie, any or specific order? | Prevents wrong-answer bugs on edge cases |

### Weak vs. Improved (DSA)
- ❌ **Weak:** Immediately writes a `HashMap` loop for "find subarray summing to `k`."
- ✅ **Improved:** *"Are array elements guaranteed positive, or can they include zero and negatives? What should we return if no subarray matches — count, indices, or boolean? And can the sum overflow 32-bit `int`?"*

---

## 2. Backend Requirement Clarification Checklist

Before designing an endpoint, service, or microservice:

| Dimension | Questions to Ask | Example Impact |
|---|---|---|
| **Authentication** | Public, session, JWT, API key, or service-to-service (mTLS/OAuth2)? | Security filter chain & caller context |
| **Authorization** | Role-only (`ADMIN`) or resource ownership/tenant-scoped (prevent IDOR)? | Method security + query-level tenant/owner filter |
| **Validation** | Format, range, length, cross-field rules, timezone (UTC?), currency precision? | Bean Validation DTOs + `400`/`422` contract |
| **Missing resources** | Return `404`, empty list `200 []`, or `403` (avoid leaking existence)? | Consistent API error contract |
| **Duplicate requests** | Is this endpoint retryable/idempotent? Need `Idempotency-Key` or unique constraint? | Double-charge prevention, `409 Conflict` vs replay `200` |
| **Transaction boundaries** | What must commit atomically? Are external HTTP/broker calls inside or outside `@Transactional`? | Prevents partial state & DB pool exhaustion |
| **External service failures** | Timeout? Retry policy? Fallback? Circuit breaker? Async queue/DLQ? | Resilience & failure UX |
| **Pagination & filtering** | Offset vs. cursor/keyset pagination? Max `pageSize`? Allowed sort columns (allowlist!)? | Prevents OOM & SQL injection via sort field |
| **Performance** | Peak RPS, p95 target, max payload/file size, rate limit per user/tenant? | Caching, async processing, streaming |
| **Audit requirements** | Who changed what, when, old/new value, retention period? | Immutable audit table / event |

### Weak vs. Improved (Backend)
- ❌ **Weak:** *"Okay, I'll build `POST /transfers` to subtract from account A and add to account B."*
- ✅ **Improved:** *"Should `POST /transfers` require an `Idempotency-Key` header so client retries can't double-debit? How should we handle insufficient funds (`422`), concurrent transfers on the same account (lock order / optimistic lock), and audit logging of both debit and credit legs?"*

---

## 3. Database Requirement Clarification Checklist

Before writing `CREATE TABLE` or proposing a NoSQL store:

| Dimension | Questions to Ask | Example Impact |
|---|---|---|
| **Relationships** | 1:1, 1:N, M:N? Optional or mandatory? Self-referencing hierarchies? | FK placement, junction tables, recursive CTEs |
| **Uniqueness** | Business keys unique globally, per tenant, or among non-deleted rows only? | Composite `UNIQUE` or partial unique index (`WHERE deleted_at IS NULL`) |
| **Deletion behavior** | Hard delete, soft delete (`deleted_at`), cascade, or restrict? | GDPR erasure vs. financial immutability & orphan prevention |
| **Query volume & patterns** | Read-heavy vs. write-heavy? Exact top 5 queries and filter combinations? | Index column ordering, normalization vs. read replicas/CQRS |
| **Index requirements** | High-cardinality equality vs. range vs. full-text/substring search? | B-tree composite order vs. GIN/trigram; write-overhead balance |
| **Consistency** | Strong ACID across rows/tables or eventual acceptable? | Single RDBMS vs. outbox/eventual read store |
| **History / versioning** | Current snapshot only, or temporal/SCD Type 2/immutable ledger? | `audit_logs` or append-only ledger rows |
| **Retention & growth** | Expected row count in 1–3 years? Archive/partition policy? | Time-based partitioning, cold storage, TTL |

### Weak vs. Improved (Database)
- ❌ **Weak:** *"I'll add an `employees` table with `id`, `name`, `email`, `deleted` boolean and make `email` unique."*
- ✅ **Improved:** *"If an employee leaves (soft delete) and rejoins later with the same email, should `email` be unique only among active rows (partial unique index in PostgreSQL)? And do we need historical records of their past departments and salaries for payroll audits?"*
