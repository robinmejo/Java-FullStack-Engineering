# Scaling & Operations: Replication, Partitioning, Sharding & Backup/PITR

![Primary-Replica Replication Topology](../../assets/databases/replication-topology.svg)

![Partitioning vs Sharding](../../assets/databases/partitioning-vs-sharding.svg)

---

## 1. Scaling Ladder (Always Climb From Bottom to Top!)
1. **Fix queries & indexes** (`EXPLAIN`, eliminate N+1, covering/composite indexes).
2. **Add connection pooling & caching** (HikariCP, Redis cache-aside for read-heavy hot keys).
3. **Vertical scaling** (more RAM so hot working set fits in buffer pool, faster NVMe SSD).
4. **Read replicas** (scales reads & HA — **NOT writes!**).
5. **Table partitioning** (keeps hot partition indexes small, instant `DROP TABLE` archival!).
6. **Sharding** (last resort — scales writes/storage horizontally at steep operational cost!).

## 2. Replication Trade-Offs
- **Synchronous replication:** Zero committed data loss on failover; adds network RTT latency to every write; if sync standby dies, writes can stall unless degraded.
- **Asynchronous replication:** Fast writes; **replication lag** means recent writes might briefly be invisible on replicas (fix with **read-your-own-writes** routing to Primary!) and failover can lose unshipped WAL transactions.

## 3. Partitioning Strategies (PostgreSQL Declarative Partitioning)
- **Range:** Time-series (`orders`, `audit_logs`, `events` by month/quarter) — most common!
- **List:** Discrete regions or status archives (`region = 'IN'`, `'EU'`).
- **Hash:** Even spread when no natural range exists.
- **Watch out:** Unique/PK constraints on partitioned tables in PG **must include the partition key**!

## 4. Sharding Strategy & Hard Problems
- **Pick shard key carefully** (`tenant_id` for B2B SaaS, `user_id` for chat) to keep 95%+ of queries single-shard!
- **Hard problems:** Cross-shard JOINs, distributed transactions (2PC/Saga), **hot keys/celebrity tenants** (split or salt hot shard!), and resharding (consistent hashing / virtual shards).

## 5. Backup & Recovery (Untested Backups = No Backups!)
- **RPO** (*Recovery Point Objective*): Max acceptable data loss (e.g., 5 min → continuous WAL archiving / PITR).
- **RTO** (*Recovery Time Objective*): Max acceptable downtime to restore service.
- **Point-in-Time Recovery (PITR):** Base physical backup + archived WAL segments lets you restore to *exact timestamp* right before an accidental `DELETE FROM users;` (without `WHERE`!).
- **Golden rule:** Automate **periodic restore drills** into an isolated environment and verify checksums + app smoke tests.
