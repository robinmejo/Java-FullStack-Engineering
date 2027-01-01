# Problem SQL-01: Employee Salary Ranking, Empty Departments & Duplicate Email Cleanup

- **Difficulty:** Intermediate → SDE-2 SQL Interview Classic
- **Dialect:** PostgreSQL 16/17 (note any MySQL 8.4 difference)
- **Concepts Tested:** `LEFT JOIN`, `COUNT(col)` vs `COUNT(*)`, `DENSE_RANK()`, `ROW_NUMBER()`, CTEs, partial unique index, `NOT EXISTS`
- **Prerequisite:** [Core SQL](../../03-Database-Engineering/02-sql-core/README.md) & [Advanced SQL](../../03-Database-Engineering/03-sql-advanced/README.md)

## Problem Statement
Given `departments(department_id, dept_name)` and `employees(employee_id, full_name, email, department_id, salary, deleted_at)`:
1. List **every** department (including departments with 0 active employees) alongside its active headcount and average active salary (`0.00` if empty).
2. Find the **top 2 distinct highest active salaries** per department (handle ties properly!).
3. List all **managers who have zero active direct reports** (watch out for `NULL`!).
4. Write a query identifying **duplicate active emails** (keeping the oldest `employee_id` and marking later rows for cleanup) — and add the PostgreSQL index preventing recurrence.

## Clarifying Questions
- Should soft-deleted employees (`deleted_at IS NOT NULL`) be excluded from counts and uniqueness checks?
- For ties in salary, should both tied employees appear in top 2 distinct salaries?
- How should case sensitivity be handled for email uniqueness (`Alice@co.com` vs `alice@co.com`)?

## Progressive Hints
- **Hint 1:** Put `e.deleted_at IS NULL` inside the `LEFT JOIN ... ON` clause — NOT inside `WHERE`!
- **Hint 2:** `DENSE_RANK()` handles ties without skipping rank `2`.
- **Hint 3:** Never use `NOT IN` when subqueries can contain `NULL` — use `NOT EXISTS`.

---
> When done attempting independently: [Solution SQL-01](../solutions/sql/01-employee-analytics-and-dedup-solution.md) · [Raw SQL](../solutions/sql/01-employee-analytics.sql)
