# Database Fundamentals: Keys, Constraints, ER Modeling & Normalization

![ER Modeling and Keys](../../assets/databases/er-modeling-and-keys.svg)

![Database Normalization Flow](../../assets/databases/normalization-1nf-to-3nf.svg)

---

## 1. DBMS vs. RDBMS & Relational Model
- **DBMS:** Software storing/managing data (includes document stores, key-value, columnar, graph).
- **RDBMS:** Enforces the relational model — tables (relations), rows (tuples), columns (attributes), typed domains, declarative SQL, ACID transactions, and **integrity constraints at the database level** (never rely solely on Java validation!).

## 2. Keys & Constraints (Push Invariants Into PostgreSQL!)

| Constraint | Purpose | Production Note |
|---|---|---|
| **Primary Key (`PK`)** | Unique, non-null row identity | Prefer `BIGINT GENERATED ALWAYS AS IDENTITY` or UUIDv7 (better B-tree locality than random UUIDv4!) |
| **Foreign Key (`FK`)** | Referential integrity across tables | **PostgreSQL does NOT auto-index FK columns** — add explicit indexes to avoid full-table scans on parent DELETE/UPDATE! |
| **Unique (`UNIQUE`)** | Prevents duplicate business keys | With soft deletes, use a **partial unique index** in PG: `CREATE UNIQUE INDEX uq_emp_active_email ON employees(email) WHERE deleted_at IS NULL;` |
| **Check (`CHECK`)** | Domain invariant | `CHECK (salary >= 0)`, `CHECK (status IN ('ACTIVE','TERMINATED'))` |
| **`NOT NULL`** | Eliminates surprise `NULL` bugs | Default every column to `NOT NULL` unless absence has real semantic meaning |

## 3. Normalization Forms (1NF → BCNF) vs. Intentional Denormalization
- **1NF:** Atomic cells, no repeating comma-separated lists.
- **2NF:** Every non-key column depends on the **entire** composite PK (eliminates partial dependency).
- **3NF:** Every non-key column depends **only** on the PK — no transitive chains (`emp_id → dept_id → dept_name`).
- **BCNF:** Every determinant is a candidate key.
- **When to denormalize intentionally:**
  1. **Historical snapshot facts:** Copying `unit_price` into `order_items` so future catalog price edits never rewrite past invoices!
  2. **Measured hot read paths:** Materialized views, read-model summaries, cached counters (always document the sync mechanism & drift risk!).

## 4. `ON DELETE` Choices
- `RESTRICT` / `NO ACTION` (default & safest — prevents accidental orphan/cascade disasters!)
- `CASCADE` (only for true composition child rows like `order_items` inside an active draft)
- `SET NULL` (optional reference like `manager_id` when a manager departs)
