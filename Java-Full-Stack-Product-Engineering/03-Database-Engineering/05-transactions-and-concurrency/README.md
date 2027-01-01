# Transactions, ACID, Isolation Levels, MVCC, Locking & Deadlocks

![Isolation Levels vs Anomalies](../../assets/databases/isolation-levels-anomalies.svg)

![PostgreSQL MVCC Row Versions](../../assets/databases/postgresql-mvcc-snapshots.svg)

---

## 1. ACID & Classic Anomalies
- **Atomicity:** All-or-nothing (WAL/undo log rollback).
- **Consistency:** Constraints, FKs, checks, and domain invariants hold before & after commit.
- **Isolation:** Concurrent transactions don't corrupt each other's view.
- **Durability:** Committed changes survive crashes (`fsync` to Write-Ahead Log).

| Anomaly | Plain-English Example |
|---|---|
| **Dirty Read** | Tx A reads Tx B's uncommitted balance, then Tx B rolls back! |
| **Non-Repeatable Read** | Tx A reads row `balance = 500`, Tx B commits `300`, Tx A re-reads same row and sees `300` |
| **Phantom Read** | Tx A counts `SELECT COUNT(*) WHERE dept = 10` (5 rows), Tx B inserts a 6th and commits, Tx A re-runs and sees 6 |
| **Lost Update** | Both Tx A and B read `balance = 500`, compute `500 - 100` in Java, and write `400` (one debit vanishes!) |
| **Write Skew** | Rule: ≥ 1 doctor on call. Both Tx A and B read 2 on-call doctors; A removes Alice, B removes Bob; both commit → **0 doctors on call!** |

---

## 2. Optimistic vs. Pessimistic Locking (Preventing Lost Updates!)

| Approach | SQL / JPA Mechanism | Best When | Failure Mode |
|---|---|---|---|
| **Atomic Conditional Update** *(often best!)* | `UPDATE accounts SET balance = balance - :amt WHERE id = :id AND balance >= :amt;` | Simple counters, wallet debits, inventory decrement | Check `rowsUpdated == 1` — zero lost updates, minimal lock duration! |
| **Optimistic Locking** | `version BIGINT` + `WHERE id = :id AND version = :v` (JPA `@Version`) | Low–medium contention, human editing forms | Throws `OptimisticLockException` → retry or return `409 Conflict` |
| **Pessimistic Locking** | `SELECT ... FROM accounts WHERE id = :id FOR UPDATE` (or `SKIP LOCKED` for job queues!) | High contention, multi-row invariants, financial transfers | Lower concurrency, deadlock risk if lock order inconsistent! |

---

## 3. Deadlocks in SQL & Prevention
- **Classic cause:** Tx 1 locks Account A then requests B; Tx 2 locks Account B then requests A.
- **Fixes:**
  1. **Always acquire row locks in deterministic ascending ID order** (`SELECT id FROM accounts WHERE id IN (:a, :b) ORDER BY id FOR UPDATE`).
  2. Keep transactions tiny and fast; set `lock_timeout` / `statement_timeout`.
  3. Catch deadlock/serialization error (`40P01` / `40001` in PostgreSQL) and **retry idempotently** with small jitter!

## 4. PostgreSQL MVCC & `VACUUM` Pitfall
- Because PG stores old & new row versions inline in heap pages, **a single forgotten idle-in-transaction connection** holds back the oldest snapshot, preventing `autovacuum` from reclaiming dead tuples → **table bloat, slower scans, and (in extreme cases) transaction ID wraparound risk!**
- Always configure `idle_in_transaction_session_timeout` in PostgreSQL production environments!
