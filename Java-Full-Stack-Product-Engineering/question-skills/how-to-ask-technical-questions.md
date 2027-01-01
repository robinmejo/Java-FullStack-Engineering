# How to Ask Technical Questions

## Why It Matters
A well-framed question often takes **5 minutes** to answer — and half the time you solve the problem yourself while writing it. A vague question wastes a senior engineer's time, invites guesswork, and erodes credibility.

---

## The 5-Part Technical Question Template

1. **Goal:** What outcome are you trying to achieve?
2. **Environment & Context:** Exact stack/versions (e.g., Java 21, Spring Boot 3.4, PostgreSQL 16, Angular 19), branch/env (local/staging/prod).
3. **Observed vs. Expected:** What actually happened (exact error message, HTTP status, trimmed stack trace, SQL query/output) vs. what you expected.
4. **What You Already Tried:** Specific hypotheses ruled out, logs checked, docs read, and minimal repro steps.
5. **Specific Ask:** A concrete question (*"Do you suspect proxy bypass, or should I verify the transaction interceptor order first?"*).

---

## Weak vs. Improved Questions

### Asking a Senior Developer for Help
- ❌ **Weak:** *"My Spring API isn't working. Can you help?"*
- ✅ **Improved:** *"In `OrderService.placeOrder()` (Spring Boot 3.4, PostgreSQL 16), calling `POST /api/v1/orders` returns 500 with `LazyInitializationException` on `order.getItems()`. I confirmed `items` is `LAZY` and the exception happens in `OrderMapper.toDto()` inside the controller after the service method returns. I tried adding `@Transactional(readOnly = true)` on the caller, which worked locally, and read about `JOIN FETCH`. Given this list endpoint is paginated, would you recommend a DTO projection or entity graph here?"*

### Sharing Logs & Errors
- ❌ **Weak:** Sending a blurry screenshot of 60 lines of unrelated startup logs.
- ✅ **Improved:** Paste the **root cause (`Caused by:`)** lines, exact exception class, failing line/query, correlation ID, and SQL parameters (with **all secrets, JWTs, and PII redacted!**).

### Asking About Unfamiliar Code
- ❌ **Weak:** *"How does this service work?"*
- ✅ **Improved:** *"I traced `InvoiceSettlementJob` from the scheduler into `LedgerService.settle()` and understand the happy path. Two things aren't clear from the code/tests: (1) why does it fetch `PENDING` rows with `FOR UPDATE SKIP LOCKED` instead of standard locking, and (2) is duplicate execution possible if a pod crashes after charging the gateway but before committing? Could we walk through that for 10 minutes?"*

### Asking About Architecture
- ❌ **Weak:** *"Why didn't we just use Kafka?"*
- ✅ **Improved:** *"I noticed `ReportExportService` polls the `export_jobs` table every 5s. Was the goal to avoid operating Kafka at our current volume (~200 jobs/day), or is there a strict ordering requirement? At what scale would you revisit moving to a broker?"*

### Discussing Performance
- ❌ **Weak:** *"This screen feels slow."*
- ✅ **Improved:** *"On staging with 120k rows in `employees`, `GET /api/v1/employees?search=ram&page=0&size=20` takes ~2.8s p95 (browser Network tab: 2.75s TTFB, 50ms download). Hibernate SQL logs show 1 main query plus 20 `SELECT`s for `department`. Before adding an index or changing fetch strategy, does department name belong in a single DTO projection query?"*

### Requesting a Code Review
- ❌ **Weak:** *"Please review PR #412."*
- ✅ **Improved:** *"PR #412 adds idempotency keys for `POST /payments` (ticket PAY-88). Focus areas: (1) race-condition handling on the unique constraint catch path in `PaymentService.java:74`, and (2) rollback behavior if the gateway times out. Out of scope: UI error copy (follow-up PR #415). Verified with `PaymentIdempotencyIT` (Testcontainers PG 16)."*

---

## Asking Before Searching vs. Doing First-Pass Homework
Spend **15–20 minutes** inspecting the exact stack trace, docs, Git blame/PR history, and logs *before* pinging someone — unless it is an active **production incident**, where you escalate immediately with impact and facts.
