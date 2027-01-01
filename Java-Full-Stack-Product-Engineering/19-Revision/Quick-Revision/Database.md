# Database Quick Revision

## SQL

- `WHERE` filters before grouping.
- `HAVING` filters after grouping.
- `JOIN` combines related rows.
- `EXISTS` tests for a matching row.
- CTE organizes query logic.
- Window functions preserve rows and compute rankings/running totals.

## Transactions

- ACID: atomic, consistent, isolated, durable.
- Isolation controls visibility.
- MVCC maintains versions for concurrency.
- Locking must be used intentionally.

## Optimization

Use execution plans, predicate selectivity, composite index order, and representative data.

```sql
SELECT employee_id, salary,
       DENSE_RANK() OVER (
           PARTITION BY department_id ORDER BY salary DESC
       ) AS salary_rank
FROM employee;
```

`DENSE_RANK` gives equal salaries the same rank without gaps; filter in an outer query or CTE when selecting a top-N rank.
