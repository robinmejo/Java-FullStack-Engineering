# Core SQL: Joins, Grouping, Subqueries, CTEs & Recursive CTEs

![SQL Logical Execution Order](../../assets/databases/sql-logical-execution-order.svg)

*Figure 1: Logical order explains why `SELECT` aliases work in `ORDER BY` but fail in `WHERE`, and why `HAVING` filters groups while `WHERE` filters individual rows.*

---

## 1. Shared Schema & Sample Data (**PostgreSQL 16/17**)
```sql
CREATE TABLE departments (
    department_id BIGINT PRIMARY KEY,
    dept_name     VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE employees (
    employee_id   BIGINT PRIMARY KEY,
    full_name     VARCHAR(100) NOT NULL,
    department_id BIGINT REFERENCES departments(department_id),
    manager_id    BIGINT REFERENCES employees(employee_id),
    salary        NUMERIC(12, 2) NOT NULL CHECK (salary >= 0)
);

INSERT INTO departments (department_id, dept_name) VALUES
    (10, 'Engineering'),
    (20, 'HR'),
    (30, 'Security');

INSERT INTO employees (employee_id, full_name, department_id, manager_id, salary) VALUES
    (1, 'Arun',  10, NULL, 120000.00),
    (2, 'Priya', 10, 1,     95000.00),
    (3, 'Rahul', 20, 1,     65000.00),
    (4, 'Meera', 10, 2,     88000.00),
    (5, 'Dev',   NULL, 1,   50000.00);
```

---

## 2. All Joins Compared (Watch `NULL` & Empty Departments!)

| Join Type | Keeps Unmatched Left? | Keeps Unmatched Right? | Use Case |
|---|---|---|---|
| `INNER JOIN` | No | No | Only employees with an assigned department |
| `LEFT JOIN` | **Yes** (NULLs on right) | No | All departments incl. `'Security'` with 0 employees! |
| `RIGHT JOIN` | No | Yes | Usually rewrite as `LEFT JOIN` for readability |
| `FULL OUTER JOIN` | **Yes** | **Yes** | Reconciliation audits (note: **MySQL lacks native `FULL OUTER JOIN`** — emulate via `LEFT UNION RIGHT`!) |
| `CROSS JOIN` | Cartesian `M × N` | — | Generating date/calendar matrices |
| **Self Join** | — | — | Employee → Manager name lookup (`e.manager_id = m.employee_id`) |

### `LEFT JOIN` + `GROUP BY` + `HAVING` (Classic Pitfall: `COUNT(*)` vs `COUNT(col)`!)
```sql
-- PostgreSQL & MySQL 8.4 compatible
SELECT
    d.dept_name,
    COUNT(e.employee_id) AS headcount,
    COALESCE(AVG(e.salary), 0) AS avg_salary
FROM departments d
LEFT JOIN employees e ON e.department_id = d.department_id
GROUP BY d.department_id, d.dept_name
ORDER BY headcount DESC, d.dept_name;
```
**Expected Output Table:**
| `dept_name` | `headcount` | `avg_salary` |
|---|---:|---:|
| Engineering | 3 | 101000.00 |
| HR | 1 | 65000.00 |
| Security | **0** | **0.00** |

- **Edge case:** Using `COUNT(*)` would wrongly report **`1`** for `Security`! Always count a **non-null right-table column** (`COUNT(e.employee_id)`).
- **Classic trap:** Putting `AND e.salary > 80000` in the **`WHERE`** clause converts your `LEFT JOIN` silently into an **`INNER JOIN`** (drops `Security`!). Put optional right-table filters inside the **`ON`** clause!

---

## 3. Correlated Subqueries vs. CTEs vs. Recursive CTEs

### Recursive CTE: Full Org-Chart Hierarchy (**PostgreSQL & MySQL 8.4**)
```sql
-- MySQL 8.4 requires: WITH RECURSIVE org AS (...) (PostgreSQL also uses WITH RECURSIVE)
WITH RECURSIVE org_tree AS (
    -- Anchor member (CEO / top node)
    SELECT employee_id, full_name, manager_id, 0 AS depth
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- Recursive member
    SELECT e.employee_id, e.full_name, e.manager_id, t.depth + 1
    FROM employees e
    JOIN org_tree t ON e.manager_id = t.employee_id
)
SELECT employee_id, full_name, manager_id, depth
FROM org_tree
ORDER BY depth, employee_id;
```
**Expected Output Table:**
| `employee_id` | `full_name` | `manager_id` | `depth` |
|---:|---|---:|---:|
| 1 | Arun | NULL | 0 |
| 2 | Priya | 1 | 1 |
| 3 | Rahul | 1 | 1 |
| 5 | Dev | 1 | 1 |
| 4 | Meera | 2 | 2 |

- **Production safeguard:** Always guard against **cycles** in bad data (in PostgreSQL 14+, use `CYCLE employee_id SET is_cycle USING path`, or add a `depth < 20` cap!).
- **PostgreSQL CTE note:** Prior to PG 12, CTEs were always optimization fences (materialized). Since **PG 12+**, non-recursive single-use CTEs are **inlined by default** unless marked `MATERIALIZED`!
- **Index note:** Ensure `manager_id` and `department_id` have B-tree indexes so recursive joins don't seq-scan at every level.
