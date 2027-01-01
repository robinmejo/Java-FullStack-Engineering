# SQL & Database Internals Interviews

### Q1. Given index `(tenant_id, status, created_at)`, which queries use it efficiently and why?
- **What the interviewer evaluates:** B-Tree leftmost-prefix intuition.
- **Fundamental explanation:** Composite B-tree keys sort lexicographically left-to-right.
- **Detailed answer:** Filtering `tenant_id` (eq) + `status` (eq) + `created_at` (range) hits the full index cleanly! Filtering `status` alone usually cannot seek efficiently.
- **Practical example:** Always order composite indexes: **Equality columns first, range/sort column last** (and include payload cols via `INCLUDE` for covering index-only scans!).
- **Follow-up questions:** Why might PostgreSQL still pick a `Seq Scan` even when an index exists? (`low selectivity / tiny table / stale stats`).
- **Common answer mistakes:** Saying 'create an index on every column' (hurts writes, VACUUM, RAM cache!).
- **SDE-2-level discussion:** Mention partial unique indexes (`WHERE deleted_at IS NULL`), functional indexes (`LOWER(email)`), and why PG doesn't auto-index Foreign Keys.

### Q2. How does PostgreSQL MVCC differ from MySQL InnoDB, and what happens if a transaction stays idle open?
- **What the interviewer evaluates:** Deep RDBMS internals beyond CRUD.
- **Fundamental explanation:** Both implement MVCC so readers don't block writers, using different version-storage designs.
- **Detailed answer:** PostgreSQL writes a **new tuple version** into heap pages (`xmin`/`xmax`) and relies on `autovacuum` to reclaim dead tuples. InnoDB updates in place and stores old versions in an **Undo Log**.
- **Practical example:** A forgotten `idle in transaction` session pins the oldest snapshot → `autovacuum` cannot clean dead rows → table bloat & slow scans!
- **Follow-up questions:** Difference between `READ COMMITTED` vs `REPEATABLE READ` (write skew!)? How does `SERIALIZABLE` SSI handle conflicts?
- **Common answer mistakes:** Confusing MVCC snapshots with table locks.
- **SDE-2-level discussion:** Explain `idle_in_transaction_session_timeout`, MySQL gap/next-key locks vs PG snapshot isolation, and keyset vs `OFFSET` pagination.
