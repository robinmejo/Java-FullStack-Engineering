# NoSQL Essentials: Redis 7 & MongoDB 7/8

## 1. Redis 7 (In-Memory Data Structure Store)

### Core Data Structures & Real Use Cases
| Type | Example Commands | Production Use Case |
|---|---|---|
| **String** | `SET k v EX 300 NX`, `INCR` | Cache values, OTPs, idempotency markers, counters |
| **Hash** | `HSET`, `HGETALL` | Compact session/user attribute maps |
| **List** | `LPUSH`, `BRPOP` | Simple FIFO work queues (prefer Streams for consumer groups!) |
| **Set** | `SADD`, `SISMEMBER`, `SINTER` | Unique tags, revoked token `jti` lookup, online IDs |
| **Sorted Set (`ZSET`)** | `ZADD`, `ZRANGE`, `ZREMRANGEBYSCORE` | **Leaderboards, sliding-window rate limiter, delayed job scheduler!** |
| **HyperLogLog / Streams** | `PFADD`, `XADD`/`XREADGROUP` | Approximate unique counts (~12 KB!), durable consumer-group streams |

### Caching Patterns & Failure Modes
- **Cache-Aside (Lazy Loading):** App checks Redis → miss → reads PG → writes Redis with TTL.
- **Classic Cache Bugs:**
  1. **Cache Stampede (Thundering Herd):** Hot key expires → 500 requests slam PG simultaneously. *Fix:* mutex/single-flight fetch, probabilistic early refresh, or jittered TTL (`ttl + random(0..60s)`).
  2. **Cache Penetration:** Queries for non-existent IDs bypass cache forever. *Fix:* cache short-TTL negative sentinel (`NOT_FOUND`) or **Bloom filter**.
  3. **Cache Avalanche:** All keys share the same TTL and expire together → always add TTL jitter!
  4. **Persistence:** `RDB` (point-in-time snapshots, faster restart, may lose minutes) vs **`AOF`** (append-only log, better durability, `everysec` fsync).
  5. **Distributed Locks Caveat:** `SET lock token NX PX 10000` + Lua atomic compare-and-delete works for *efficiency*, **NOT absolute correctness** under GC pauses or async replication failover (always pair with DB fencing tokens/unique constraints for money!).
- **Memory eviction:** Set `maxmemory` + `allkeys-lru` / `volatile-ttl` explicitly so caches don't crash on OOM!

---

## 2. MongoDB 7/8 (Document Database)

### When MongoDB Fits vs. When PostgreSQL Is Better
- **Fits well:** Variable/evolving schemas (product catalogs with wildly different attributes), self-contained aggregates read/written whole, high write volume with natural document locality.
- **Prefer PostgreSQL when:** Heavy multi-entity joins, strict financial ACID invariants, complex ad-hoc reporting, relational integrity. *(Note: PG `JSONB` + GIN covers many "semi-structured" needs without running a second database!)*

### Embedding vs. Referencing Rule
- **Embed** when data is **1:few**, strictly owned, always read together, and unbounded growth is impossible (e.g., `addresses[]` inside a user profile).
- **Reference** when data is **1:many/unbounded** (comments, orders, audit logs — max **16 MB document size limit!**) or updated independently by multiple writers.

### Indexing & Transactions
- **ESR Rule** for compound indexes: **E**quality → **S**ort → **R**ange (matches B-tree leftmost prefix intuition!).
- Multi-document ACID transactions exist (replica sets / sharded clusters since Mongo 4.0/4.2), but carry performance cost — model aggregates so 95% of writes remain single-document atomic!
