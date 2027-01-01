# Advanced SQL: Window Functions, `CASE`, `UNION`, `EXISTS`, Views, Procs & Triggers

> **Dialect:** Examples use **PostgreSQL 16/17** (standard ANSI window syntax works in **MySQL 8.4** too; syntax differences noted inline).

---

## 1. Window Functions (`ROW_NUMBER` vs `RANK` vs `DENSE_RANK`)
Unlike `GROUP BY` (which collapses rows), window functions compute values **across a partition while preserving every individual row**.

### Ranking Salaries Inside Each Department (With Tie Demo!)
Suppose `Engineering` has salaries `[120000, 120000, 95000, 88000]`:
```sql
SELECT
    full_name,
    department_id,
    salary,
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC, employee_id ASC) AS rn,
    RANK()       OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk,
    DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS drnk
FROM employees
WHERE department_id = 10;
```
**Expected Output (Illustrative tie scenario with `Kiran = 120000`):**
| `full_name` | `salary` | `rn` | `rnk` | `drnk` |
|---|---:|---:|---:|---:|
| Arun | 120000 | 1 | 1 | 1 |
| Kiran | 120000 | 2 | 1 | 1 |
| Priya | 95000 | 3 | **3** *(gap!)* | **2** *(no gap!)* |
| Meera | 88000 | 4 | 4 | 3 |

- **When to use each:**
  - `ROW_NUMBER()` → Deduplication / exactly 1 row per group (always add a deterministic tie-breaker like `employee_id ASC`!).
  - `RANK()` → Sports standings (1, 1, 3).
  - `DENSE_RANK()` → *"Find 2nd highest distinct salary"* (`WHERE drnk = 2` → works cleanly even with ties!).
- **Also master:** `LAG()` / `LEAD()` (month-over-month deltas, session gaps), running `SUM(amount) OVER (ORDER BY created_at ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` (note `ROWS` vs default `RANGE` with duplicate timestamps!).

---

## 2. `CASE`, `UNION` vs `UNION ALL`, and `EXISTS` vs `NOT IN`
- **`CASE` (conditional aggregation):** Single-pass pivot without extra joins!
  ```sql
  SELECT
      COUNT(*) FILTER (WHERE status = 'ACTIVE') AS active_pg, -- PG clean syntax
      SUM(CASE WHEN status = 'TERMINATED' THEN 1 ELSE 0 END) AS terminated_ansi
  FROM employees;
  ```
- **`UNION` vs `UNION ALL`:** `UNION` sorts/hashes to remove duplicates (extra CPU/memory). Always prefer **`UNION ALL`** when rows are already disjoint or duplicates are wanted!
- **`NOT IN` with `NULL` trap (HUGE bug!):**
  ```sql
  -- If ANY row in sub.manager_id is NULL, `NOT IN` returns ZERO rows (SQL 3-valued logic)!
  SELECT employee_id FROM employees WHERE employee_id NOT IN (SELECT manager_id FROM employees); -- BUG!

  -- SAFE & NULL-immune:
  SELECT e.employee_id
  FROM employees e
  WHERE NOT EXISTS (
      SELECT 1 FROM employees sub WHERE sub.manager_id = e.employee_id
  );
  ```

---

## 3. Views, Materialized Views, Stored Procedures, Functions & Triggers

| Object | Behavior | When to Use / Avoid |
|---|---|---|
| **View** | Saved query (not stored rows) | Reusable reporting abstraction, column masking; watch hidden nested-view perf issues |
| **Materialized View** (PG native; MySQL lacks native) | Stores computed result on disk; refresh manually (`REFRESH MATERIALIZED VIEW CONCURRENTLY`) | Heavy dashboards tolerating stale reads |
| **Stored Proc / Function** | Server-side logic (`PL/pgSQL`) | Rare targeted batch/invariant jobs; avoid burying core domain logic where testing, versioning, and code review suffer! |
| **Trigger** | Auto-fires on `INSERT`/`UPDATE`/`DELETE` | `updated_at` timestamp, strict immutable audit log; **avoid hidden cascading business side effects** (hard to debug!) |
