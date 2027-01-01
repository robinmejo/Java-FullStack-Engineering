# Database Engineering

## Learning Objectives

- Model entities and relationships.
- Write correct, maintainable SQL.
- Understand indexes and execution plans.
- Choose isolation and locking behavior.
- Operate relational and non-relational systems.

## Learning Order

1. DBMS and relational concepts
2. Normalization and SQL
3. Joins, CTEs, windows
4. Transactions and isolation
5. Indexes and query plans
6. Pooling, replication, partitioning
7. PostgreSQL, MySQL, Redis, MongoDB

## SQL Example

```sql
CREATE TABLE employee (
    id BIGINT PRIMARY KEY,
    department_id BIGINT NOT NULL,
    name VARCHAR(100) NOT NULL
);

CREATE INDEX ix_employee_department_id
    ON employee (department_id);

INSERT INTO employee (id, department_id, name) VALUES
    (1, 10, 'Asha'),
    (2, 10, 'Ben'),
    (3, 20, 'Chen');
```

```sql
SELECT department_id, COUNT(*) AS employee_count
FROM employee
GROUP BY department_id
ORDER BY employee_count DESC;
```

Expected result:

| department_id | employee_count |
|---:|---:|
| 10 | 2 |
| 20 | 1 |

The index supports selective filtering or joins on `department_id`, but does not guarantee a benefit for this aggregate if most rows must be read. Use `EXPLAIN` with representative data to check the access plan.

## JDBC Parameter Binding

```java
String sql = "SELECT id, name FROM employee WHERE department_id = ?";
try (Connection connection = dataSource.getConnection();
     PreparedStatement statement = connection.prepareStatement(sql)) {
    statement.setLong(1, departmentId);
    try (ResultSet rows = statement.executeQuery()) {
        while (rows.next()) {
            System.out.println(rows.getLong("id") + ": " + rows.getString("name"));
        }
    }
}
```

`PreparedStatement` binds data separately from SQL syntax and reduces injection risk. Try-with-resources closes the result set, statement, and connection in reverse order. In application code, map rows to domain/DTO objects rather than printing them.

For multiple writes, disable auto-commit, execute the statements, commit on success, and roll back on failure—or use a framework transaction boundary. Do not hold a connection while waiting for unrelated network calls.

## Transactions

| Isolation | Typical anomaly risk |
|---|---|
| Read uncommitted | Dirty reads |
| Read committed | Non-repeatable/phantom reads may occur depending on implementation |
| Repeatable read | Prevents repeatable-read patterns; phantom behavior differs by engine |
| Serializable | Strongest serializable behavior |

Always verify the exact engine and MVCC behavior.

## Index Rule

An index reduces lookup work but adds storage and write cost. Composite index order matters for leading-column filtering and sorting.

## Debugging a Slow Query

1. Capture the actual parameters.
2. Run `EXPLAIN` or the engine equivalent.
3. Inspect estimated vs actual rows.
4. Check predicate selectivity and join order.
5. Verify data types and functions.
6. Add or change an index only with evidence.
7. Compare performance on representative data.

## Database Selection

- PostgreSQL/MySQL: relational transactions and flexible SQL.
- Redis: low-latency caching and specific ephemeral/shared state.
- MongoDB: document-oriented flexible data model with operational and consistency considerations.

## Exercises

1. Normalize an order table.
2. Write rank and running-total window queries.
3. Diagnose a missing-index query plan.
4. Explain a lost-update scenario and solve it with locking or a conditional update.
