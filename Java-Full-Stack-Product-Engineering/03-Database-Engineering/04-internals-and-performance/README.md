# Database Internals & Performance: Indexes, `EXPLAIN` & Connection Pooling

![B-Tree Index Lookup](../../assets/databases/btree-index-lookup.svg)

![Covering Index vs Heap Lookup](../../assets/databases/covering-index-vs-heap.svg)

---

## 1. B-Tree Indexes & the Composite Leftmost-Prefix Rule

Suppose you create:
```sql
CREATE INDEX idx_orders_tenant_status_created
    ON orders (tenant_id, status, created_at DESC);
```

| Query `WHERE` Predicate | Uses This Index Effectively? | Why? |
|---|---|---|
| `tenant_id = 5` | ✅ Full prefix | Starts at col 1 |
| `tenant_id = 5 AND status = 'PAID'` | ✅ Full prefix | Equality on cols 1–2 |
| `tenant_id = 5 AND status = 'PAID' AND created_at >= '...'` | ✅ Optimal! | **Equality columns FIRST, range column LAST** |
| `tenant_id = 5 AND created_at >= '...'` | ⚠️ Partial (col 1 only) | Skips `status` — cannot seek directly to `created_at` |
| `status = 'PAID'` | ❌ Usually Seq Scan | Missing leftmost column `tenant_id`! |
| `LOWER(email) = 'a@b.com'` | ❌ Unless functional index `ON users (LOWER(email))` exists! | Wrapping an indexed column in a function hides it from B-tree |

- **High selectivity matters:** An index on a 50/50 boolean (`is_active`) alone is rarely picked by the planner — a **partial index** (`WHERE is_active = false` if only 1% are inactive!) is tiny and blazing fast!
- **Keyset (cursor) pagination vs. `OFFSET`:** `OFFSET 100000 LIMIT 20` forces the DB to scan & discard 100,020 rows. Keyset pagination (`WHERE (created_at, id) < (:lastTs, :lastId) ORDER BY created_at DESC, id DESC LIMIT 20`) stays `O(log N)` even on page 5,000!

---

## 2. Reading `EXPLAIN (ANALYZE, BUFFERS)` — *Illustrative Structure Only!*
> **Important:** The output below is an **illustrative example** showing *how to read* PostgreSQL plan nodes — never fabricated live benchmarks! Run `EXPLAIN (ANALYZE, BUFFERS)` on your actual PostgreSQL 16/17 database (remember: `ANALYZE` **actually executes** the query — wrap mutating statements in `BEGIN; ... ROLLBACK;`!).

```sql
-- Illustrative plan shape (NOT measured output):
-- Index Scan using idx_orders_tenant_status_created on orders  (cost=...) (actual time=... rows=20 loops=1)
--   Index Cond: ((tenant_id = 5) AND (status = 'PAID'))
--   Buffers: shared hit=... read=...
```
**What to look for first:**
1. **`actual rows` vs. `planned rows` mismatch** (>10× off → stale statistics! Run `ANALYZE table_name;`.)
2. **`Seq Scan`** on a large table filtering only a tiny % of rows.
3. **`Sort Method: external merge Disk`** (`work_mem` spilled to disk — slow!).
4. **High `Buffers: shared read`** (disk I/O) vs `shared hit` (cache).
5. **`Nested Loop` over 50k rows** executing an unindexed inner lookup.

*(MySQL 8.4 uses `EXPLAIN ANALYZE` as well; look at `type` (`ALL` = full scan, `ref`/`range`/`const`), `key`, `rows`, and `Extra` (`Using filesort`, `Using temporary`, `Using index` = covering!).)*

---

## 3. Connection Pooling (HikariCP Sizing Reality)
- Opening a fresh TCP + TLS + PG backend process per request is catastrophically expensive. **HikariCP** (Spring Boot default) reuses persistent pooled connections.
- **Common mistake:** Setting `maximumPoolSize = 200` on a 4-vCPU PostgreSQL server! That increases context switching, lock contention, and RAM pressure — making throughput **worse**.
- **Starting formula (benchmark under load!):** Often `pool_size ≈ (core_count × 2) + effective_spindle_count` per DB instance (divided across app replicas!). Keep DB transactions **short** — never hold a pooled connection open while calling external HTTP APIs or Kafka!
