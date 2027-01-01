# Database Interview Guide

## Indexes

An index helps lookup and ordering based on key prefix rules. It increases write and storage cost. Composite indexes follow the leftmost or leading-column rules defined by the engine.

## Isolation Levels

Explain read committed and repeatable read in terms of anomaly prevention and engine implementation. For PostgreSQL/MySQL, verify MVCC and transaction behavior because serialization and phantom behavior can differ.

## Window Function

```sql
SELECT employee_id,
       salary,
       RANK() OVER (
           PARTITION BY department_id
           ORDER BY salary DESC
       ) AS salary_rank
FROM employee;
```

## `WHERE` vs `HAVING`

`WHERE` filters rows before grouping. `HAVING` filters grouped rows after aggregation.

## Optimizing a Slow Query

Capture parameters and actual plan, inspect row estimates, predicate selectivity, joins, indexes, and data types. Tune the query, data model, or hardware based on evidence.
