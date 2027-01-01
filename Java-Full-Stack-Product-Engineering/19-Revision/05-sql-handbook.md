# SQL & Database Internals Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Logical exec order** | FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT. |
| **`ROW_NUMBER` / `RANK` / `DENSE_RANK`** | 1,2,3 / 1,1,3 (gap) / 1,1,2 (no gap). |
| **`NOT IN` + `NULL` trap** | Returns 0 rows — always use **`NOT EXISTS`**! |
| **Composite index order** | Equality columns first, range/sort last (+ `INCLUDE` for covering index-only scan). |
| **PG vs MySQL** | PG: heap tuples + `autovacuum` + no auto FK index + transactional DDL. MySQL: clustered PK + Undo Log + gap locks. |
| **Redis pitfalls** | Stampede (single-flight), penetration (negative cache/Bloom), avalanche (TTL jitter). |

- **Deep Dive Reference:** [Open Full Domain Guide](../03-Database-Engineering/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
