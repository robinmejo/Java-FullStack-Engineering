# How to Debug Effectively (Hypothesis-Driven Method)

## Why Random Guessing Fails
Shotgun debugging (*"change an annotation, restart, pray"*) wastes hours and often creates *new* bugs that mask the real one. Senior engineers debug like scientists: **observe → isolate → hypothesize → test one variable → prove root cause → add a regression test**.

---

## The 6-Step Debugging Loop

1. **Reproduce Reliably:** Capture the exact failing input, headers, user role, SQL state, and steps. If it's flaky, suspect **concurrency, shared mutable state, clock/timezone, caching, or external timeout**.
2. **Read the Full Error (Bottom-Up):** In Java/Spring stack traces, the *top* is often a wrapper (`ServletException`, `TransactionSystemException`). Jump straight to the **innermost `Caused by:`** in *your* package.
3. **Narrow the Boundary (Binary Search the Flow):** Cut the full-stack flow in half:
   - Browser DevTools **Network** tab: Did Angular send the right URL, headers, JWT, and JSON?
   - Spring **Controller / Security**: Did the request pass CORS & `SecurityFilterChain`? What HTTP status came back?
   - **Service / Hibernate SQL logs**: Did the expected SQL execute? How many queries fired?
   - **PostgreSQL directly**: Does the query return the right rows and finish fast?
4. **State One Falsifiable Hypothesis:** *"I believe `@Transactional` didn't roll back because `methodB()` was called via `this.methodB()`, bypassing the Spring proxy."*
5. **Prove or Disprove:** Set a breakpoint, inspect `this.getClass()` (proxy class vs. raw class), log transaction active state (`TransactionSynchronizationManager.isActualTransactionActive()`), or run the SQL with `EXPLAIN`.
6. **Fix Root Cause + Guardrail:** Fix cleanly *and* write a failing-then-passing unit/integration test so the bug cannot quietly return.

---

## Fast-Lookup Debugging Matrix (Full Stack)

| Symptom | First 3 Places to Check |
|---|---|
| Angular gets `401` on valid login | JWT `Authorization: Bearer ...` header in Network tab; token `exp`/clock skew; `SecurityFilterChain` matcher order |
| Angular gets `CORS` error | Preflight `OPTIONS` response headers; `allowedOrigins` vs exact scheme/host/port; `SecurityFilterChain` `.cors(...)` enabled |
| Spring `403` when authenticated | Role prefix mismatch (`ROLE_ADMIN` vs `hasAuthority('ADMIN')` / `hasRole('ADMIN')`); `@EnableMethodSecurity` missing |
| Data didn't roll back on exception | Checked exception without `rollbackFor`; self-invocation (`this.method()`); exception caught & swallowed inside method |
| `LazyInitializationException` | Accessing lazy association in Controller/Jackson serializer outside tx; fix with DTO projection / `JOIN FETCH` |
| Endpoint slow / hanging | N+1 SQL logs; missing index; external HTTP call inside `@Transactional`; HikariCP pool exhausted |
| Angular UI doesn't update | Mutated array/object in place with `OnPush`; unsubscribed Observable; forgot to assign/update Signal |
| Memory grows until OOM | Unbounded `Map`/static cache; unclosed streams/connections; RxJS subscription leak; heap dump analysis (`jmap` / Eclipse MAT) |
| High CPU in Java | Thread dump (`jstack` / `jcmd <pid> Thread.print`) twice 5s apart; look for RUNNABLE loops, regex ReDoS, GC thrashing |

> **Remember:** Remove temporary debug logs before committing, and **never log raw passwords, JWTs, API keys, or PII** even while debugging locally.
