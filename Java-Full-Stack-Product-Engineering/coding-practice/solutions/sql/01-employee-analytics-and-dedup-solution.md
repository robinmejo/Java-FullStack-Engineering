# Solution SQL-01: Employee Ranking, Empty Departments & Dedup

- **Problem:** [01-employee-analytics-and-dedup.md](../../sql/01-employee-analytics-and-dedup.md)
- **Raw SQL Script:** [01-employee-analytics.sql](01-employee-analytics.sql) *(Illustrative/static verification — PostgreSQL server not launched in this sandbox)*

## Expected Result Highlights (Using Seed Data in `.sql`)
1. **Empty departments preserved:** `Security` reports `headcount = 0, avg_salary = 0.00` because `e.deleted_at IS NULL` lives in `ON` (not `WHERE`) and we use `COUNT(e.employee_id)` (not `COUNT(*)`).
2. **Top 2 distinct salaries:** `DENSE_RANK() OVER (PARTITION BY department_id ORDER BY salary DESC)` ensures tied top salaries share rank `1` and the next distinct salary gets rank `2` (never skipped!).
3. **Zero-report employees (`NOT EXISTS`):** Immune to `NULL manager_id` rows (unlike `NOT IN` which silently returns 0 rows!).
4. **Preventing future duplicates (PostgreSQL):**
   ```sql
   CREATE UNIQUE INDEX uq_employees_active_lower_email
       ON employees (LOWER(email))
       WHERE deleted_at IS NULL;
   ```
   *(MySQL 8.4 lacks partial indexes — use a generated column `active_email VARCHAR(150) AS (IF(deleted_at IS NULL, LOWER(email), NULL)) STORED` with a `UNIQUE` constraint!)*
