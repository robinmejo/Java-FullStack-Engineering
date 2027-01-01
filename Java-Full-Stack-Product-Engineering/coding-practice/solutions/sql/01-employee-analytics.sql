-- PostgreSQL 16/17 Schema, Seed Data, and Solution Queries (SQL-01)
-- Status: Static SQL script (not executed against a live DB in this workspace)

CREATE TABLE departments (
    department_id BIGINT PRIMARY KEY,
    dept_name     VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE employees (
    employee_id   BIGINT PRIMARY KEY,
    full_name     VARCHAR(100) NOT NULL,
    email         VARCHAR(150) NOT NULL,
    department_id BIGINT REFERENCES departments(department_id),
    manager_id    BIGINT REFERENCES employees(employee_id),
    salary        NUMERIC(12, 2) NOT NULL CHECK (salary >= 0),
    deleted_at    TIMESTAMPTZ
);

INSERT INTO departments (department_id, dept_name) VALUES
    (10, 'Engineering'),
    (20, 'HR'),
    (30, 'Security');

INSERT INTO employees (employee_id, full_name, email, department_id, manager_id, salary, deleted_at) VALUES
    (1, 'Arun',   'arun@corp.com',   10, NULL, 120000.00, NULL),
    (2, 'Kiran',  'kiran@corp.com',  10, 1,    120000.00, NULL),
    (3, 'Priya',  'priya@corp.com',  10, 1,     95000.00, NULL),
    (4, 'Meera',  'meera@corp.com',  10, 3,     88000.00, NULL),
    (5, 'Rahul',  'rahul@corp.com',  20, 1,     65000.00, NULL),
    (6, 'OldDup', 'PRIYA@corp.com',  10, 1,     80000.00, NULL);

-- Q1: All departments including empty ones
SELECT
    d.dept_name,
    COUNT(e.employee_id) AS active_headcount,
    COALESCE(ROUND(AVG(e.salary), 2), 0.00) AS avg_salary
FROM departments d
LEFT JOIN employees e
    ON e.department_id = d.department_id
   AND e.deleted_at IS NULL
GROUP BY d.department_id, d.dept_name
ORDER BY active_headcount DESC, d.dept_name;

-- Q2: Top 2 distinct active salaries per department
WITH ranked AS (
    SELECT
        department_id,
        full_name,
        salary,
        DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS drnk
    FROM employees
    WHERE deleted_at IS NULL AND department_id IS NOT NULL
)
SELECT department_id, full_name, salary, drnk
FROM ranked
WHERE drnk <= 2
ORDER BY department_id, drnk, full_name;

-- Q3: Active employees with zero active direct reports (NULL-safe)
SELECT e.employee_id, e.full_name
FROM employees e
WHERE e.deleted_at IS NULL
  AND NOT EXISTS (
      SELECT 1 FROM employees sub
      WHERE sub.manager_id = e.employee_id
        AND sub.deleted_at IS NULL
  )
ORDER BY e.employee_id;

-- Q4: Find duplicate active emails (case-insensitive) keeping earliest employee_id
WITH dupes AS (
    SELECT
        employee_id,
        email,
        ROW_NUMBER() OVER (PARTITION BY LOWER(email) ORDER BY employee_id ASC) AS rn
    FROM employees
    WHERE deleted_at IS NULL
)
SELECT employee_id, email
FROM dupes
WHERE rn > 1;

-- Guardrail index (run AFTER deduplicating!)
-- CREATE UNIQUE INDEX uq_employees_active_lower_email
--     ON employees (LOWER(email))
--     WHERE deleted_at IS NULL;
