# PostgreSQL 16/17 vs. MySQL 8.4 (InnoDB) — Practical Comparison

| Topic | PostgreSQL 16/17 | MySQL 8.4 LTS (InnoDB) |
|---|---|---|
| **Auto-generated PK** | `BIGINT GENERATED ALWAYS AS IDENTITY` | `BIGINT AUTO_INCREMENT` |
| **MVCC Storage** | New row version in Heap + `xmin`/`xmax`; `autovacuum` cleans dead tuples | In-place update + **Undo Log** for old versions; secondary indexes hold PK pointer |
| **Clustered PK** | Heap table (unordered); PK is a separate secondary index | **Clustered table** ordered physically by Primary Key (random UUIDv4 PK causes severe page splits!) |
| **Default Isolation** | `READ COMMITTED` | `REPEATABLE READ` (with **gap/next-key locks**!) |
| **`FULL OUTER JOIN`** | Native | Not native (emulate with `LEFT UNION RIGHT`) |
| **Case-insensitive match** | `ILIKE` / `citext` / functional index | Depends on column collation (default often CI!) |
| **Partial / Expression Index** | Native (`WHERE deleted_at IS NULL`, `LOWER(email)`) | Functional indexes supported (8.0+); partial indexes not native |
| **`RETURNING` clause** | Native (`INSERT ... RETURNING id`) | Not supported on `INSERT`/`UPDATE` |
| **JSON** | `JSONB` (binary, indexable with **GIN**!) | `JSON` (binary internal + generated columns for indexing) |
| **FK Auto-Index** | **NO — must index FKs manually!** | **YES** (auto-creates index if none exists) |
| **DDL Transactions** | **Transactional DDL** (`CREATE`/`ALTER`/`DROP` can roll back!) | DDL causes **implicit commit**! |
| **Upsert syntax** | `INSERT ... ON CONFLICT (email) DO UPDATE SET ...` | `INSERT ... ON DUPLICATE KEY UPDATE ...` |
| **Pagination** | `LIMIT 20 OFFSET 40` | `LIMIT 40, 20` or `LIMIT 20 OFFSET 40` |

> **Remember:** Never blindly assume MySQL and PostgreSQL share locking or isolation semantics — InnoDB's **next-key/gap locks** in `REPEATABLE READ` frequently surprise engineers migrating from PostgreSQL (and PG's **lack of auto-FK indexes** + **`autovacuum` bloat** surprise engineers migrating from MySQL!).
