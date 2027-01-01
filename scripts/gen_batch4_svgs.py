"""Generate Batch 4 Database Engineering SVG diagrams (9 verified SVGs)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from svg_builder import SvgCanvas

OUT = ROOT / "Java-Full-Stack-Product-Engineering" / "assets" / "databases"


def gen_er_keys() -> None:
    c = SvgCanvas(1020, 410, "ER Modeling — Primary, Foreign & Junction Keys",
                  "Entity-relationship diagram showing departments, employees, projects, and employee_projects M:N junction table with PK/FK relationships.")
    c.header("ER Modeling — 1:N and M:N Relationships with Keys", "PostgreSQL relational model · Surrogate PKs + UNIQUE business keys + explicit junction table", y=34)

    c.er_table(36, 98, 225, "departments", [
        ("PK", "department_id", "BIGINT"),
        ("UQ", "code", "VARCHAR(20)"),
        ("", "name", "VARCHAR(100)"),
        ("", "status", "VARCHAR(20)"),
    ], tone="teal")

    c.er_table(330, 88, 250, "employees", [
        ("PK", "employee_id", "BIGINT"),
        ("UQ", "email", "VARCHAR(150)"),
        ("", "full_name", "VARCHAR(120)"),
        ("FK", "department_id", "BIGINT"),
        ("FK", "manager_id", "BIGINT NULL"),
        ("", "salary", "NUMERIC(12,2)"),
    ], tone="blue")

    c.er_table(650, 98, 195, "employee_projects", [
        ("PK", "employee_id", "BIGINT FK"),
        ("PK", "project_id", "BIGINT FK"),
        ("", "role", "VARCHAR(40)"),
        ("", "assigned_on", "DATE"),
    ], tone="amber")

    c.er_table(878, 110, 120, "projects", [
        ("PK", "project_id", "BIGINT"),
        ("UQ", "slug", "VARCHAR(60)"),
        ("", "title", "TEXT"),
    ], tone="green")

    c.arrow(261, 150, 330, 178, label="1 : N", label_dy=-10, marker="arrow-blue")
    c.arrow(580, 146, 650, 146, label="1 : N", label_dy=-10, marker="arrow-amber")
    c.arrow(878, 162, 845, 162, label="1 : N", label_dy=-10, marker="arrow-green")
    # Self-reference arc for manager_id
    c.polyline_arrow([(455, 224), (455, 268), (370, 268), (370, 224)], label="self FK (manager_id)", label_pos=(412, 286), color="#2563EB", marker="arrow-blue")

    c.badge(120, 330, "Always index Foreign Key columns in PostgreSQL (PG does NOT auto-index FKs!)", tone="red", w=780)
    c.footer("Composite PK (employee_id, project_id) enforces one row per employee-project assignment and avoids redundant surrogate ID.")
    c.save(OUT / "er-modeling-and-keys.svg")


def gen_normalization() -> None:
    c = SvgCanvas(1040, 340, "Database Normalization Flow 1NF to 3NF",
                  "Progression from unnormalized table with repeating groups to 1NF atomic columns, 2NF removing partial dependencies, and 3NF removing transitive dependencies.")
    c.header("Normalization Progression — Eliminating Update Anomalies", "Normalize by default for OLTP correctness; denormalize selectively ONLY after measuring reads", y=34)

    c.box(30, 88, 220, 168, "UNF (Raw Sheet)", ["Repeating comma lists", "skills='Java,SQL,Angular'", "Insert/update/delete bugs", "Hard to index or filter"], tone="red")
    c.box(282, 88, 220, 168, "1NF (Atomic Values)", ["1 value per cell", "Primary key defined", "No repeating column groups", "employee_skills rows"], tone="amber")
    c.box(534, 88, 220, 168, "2NF (No Partial Dep)", ["In 1NF + non-key cols", "depend on FULL composite", "PK (not just half of it!)", "Split project title out"], tone="blue")
    c.box(786, 88, 224, 168, "3NF (No Transitive Dep)", ["In 2NF + non-key cols", "depend ONLY on PK", "dept_name → departments", "Zero redundant facts"], tone="green")

    c.arrow(250, 172, 282, 172)
    c.arrow(502, 172, 534, 172)
    c.arrow(754, 172, 786, 172)

    c.badge(180, 276, "BCNF: every determinant must be a candidate key · Intentional denormalization = read cache/snapshot (e.g., order_item unit_price!)", tone="teal", w=680)
    c.footer("Note: Copying product price onto order_items is NOT bad normalization — it is capturing an immutable historical fact!")
    c.save(OUT / "normalization-1nf-to-3nf.svg")


def gen_btree_index() -> None:
    c = SvgCanvas(1020, 410, "B-Tree Index Lookup Structure",
                  "Balanced B+ tree showing root node, internal branch pages, doubly-linked leaf pages storing sorted keys and heap row pointers (TIDs).")
    c.header("B-Tree (B+ Tree) Index Lookup — O(log N) Disk Pages", "Finding employee_id = 42 in 10M rows takes only 3–4 balanced page reads (vs. scanning every heap page)", y=34)

    c.box(390, 78, 240, 50, "Root Page", ["[ 1..30 | 31..60 | 61..99 ]"], tone="purple", mono_lines=True)

    c.box(110, 168, 220, 50, "Internal [1..30]", ["ptrs → leaves"], tone="blue")
    c.box(400, 168, 220, 50, "Internal [31..60]", ["[ 31..45 | 46..60 ]"], tone="amber", mono_lines=True)
    c.box(690, 168, 220, 50, "Internal [61..99]", ["ptrs → leaves"], tone="blue")

    c.arrow(450, 128, 220, 168, color="#64748B")
    c.arrow(510, 128, 510, 168, color="#D97706", marker="arrow-amber", stroke_width=2.2)
    c.arrow(570, 128, 800, 168, color="#64748B")

    leaves = [
        (46, "Leaf [1..15]", ["TIDs..."], "slate"),
        (238, "Leaf [16..30]", ["TIDs..."], "slate"),
        (430, "Leaf [31..45]", ["42 → (pg 18, slot 4)"], "green"),
        (622, "Leaf [46..60]", ["TIDs..."], "slate"),
        (814, "Leaf [61..99]", ["TIDs..."], "slate"),
    ]
    for lx, title, lines, tone in leaves:
        c.box(lx, 260, 162, 56, title, lines, tone=tone, title_size=11, line_size=9.5, shadow=False)
    for lx in (46, 238, 430, 622):
        c.arrow(lx + 162, 288, lx + 192, 288, color="#0D9488", both=True, stroke_width=1.3)

    c.arrow(510, 218, 510, 260, color="#16A34A", marker="arrow-green", stroke_width=2.2)
    c.box(380, 344, 260, 40, "Table Heap Page 18, Slot 4 → Row Data", [], tone="teal", title_size=11)
    c.arrow(510, 316, 510, 344, color="#0D9488", marker="arrow-green")

    c.footer("Doubly-linked leaves make range scans (BETWEEN, >, <, ORDER BY) blazingly fast! Composite index rule: equality cols first, range last.")
    c.save(OUT / "btree-index-lookup.svg")


def gen_covering_index() -> None:
    c = SvgCanvas(1000, 330, "Covering Index (Index-Only Scan) vs Regular Index Scan",
                  "Side-by-side comparison showing regular index scan making random heap fetches vs covering index INCLUDE returning all needed columns straight from leaf pages.")
    c.header("Regular Index Scan vs. Covering Index (Index-Only Scan)", "CREATE INDEX idx_emp_dept_inc ON employees (department_id) INCLUDE (full_name, salary);", y=34)

    c.panel(36, 78, 444, 198, "Regular Index (dept_id only)", fill="#FEF2F2", stroke="#DC2626")
    c.box(64, 124, 164, 62, "Index Leaf", ["dept_id = 10", "→ TID list"], tone="amber")
    c.box(282, 124, 170, 62, "Heap Table Pages", ["Random I/O fetches", "for full_name, salary"], tone="red")
    c.arrow(228, 155, 282, 155, label="extra hop!", label_dy=-10, marker="arrow-red", color="#DC2626")
    c.text(258, 232, "Costly when matching many rows (random I/O)", size=11, color="#7F1D1D", anchor="middle", weight="600")

    c.panel(520, 78, 444, 198, "Covering Index (with INCLUDE)", fill="#F0FDF4", stroke="#16A34A")
    c.box(556, 124, 240, 62, "Index Leaf", ["key: dept_id = 10", "payload: full_name, salary"], tone="green")
    c.box(836, 124, 102, 62, "Result", ["Returned", "directly!"], tone="teal")
    c.arrow(796, 155, 836, 155, marker="arrow-green", color="#16A34A")
    c.text(742, 232, "Zero heap fetches if Visibility Map says all-visible!", size=11, color="#14532D", anchor="middle", weight="600")

    c.footer("Trade-off: extra payload columns bloat index size & slow INSERT/UPDATE/VACUUM slightly — add only for verified hot queries.")
    c.save(OUT / "covering-index-vs-heap.svg")


def gen_sql_exec_order() -> None:
    c = SvgCanvas(1040, 320, "SQL Logical Execution Order",
                  "Visual pipeline contrasting written SQL order with logical execution order: FROM/JOIN, WHERE, GROUP BY, HAVING, SELECT, DISTINCT, ORDER BY, LIMIT/OFFSET.")
    c.header("SQL Logical Execution Order (Why SELECT Aliases Fail in WHERE)", "You WRITE SELECT first — the database LOGICALLY evaluates FROM & WHERE first", y=34)

    steps = [
        ("1. FROM / JOIN", "Build row set", "blue"),
        ("2. WHERE", "Filter rows", "amber"),
        ("3. GROUP BY", "Form buckets", "teal"),
        ("4. HAVING", "Filter buckets", "amber"),
        ("5. SELECT", "Compute + alias", "green"),
        ("6. DISTINCT", "Dedupe output", "purple"),
        ("7. ORDER BY", "Sort result", "blue"),
        ("8. LIMIT", "Slice rows", "slate"),
    ]
    for i, (title, sub, tone) in enumerate(steps):
        sx = 28 + i * 124
        c.box(sx, 114, 112, 64, title, [sub], tone=tone, title_size=10.5, line_size=9.5, shadow=False)
        if i < len(steps) - 1:
            c.arrow(sx + 112, 146, sx + 124, 146)

    c.badge(110, 212, "Window Functions (OVER ...) execute conceptually during SELECT — AFTER WHERE & GROUP BY!", tone="purple", w=820)
    c.text(520, 260, "So you CANNOT write `WHERE ROW_NUMBER() OVER (...) = 1` — wrap in a CTE/subquery first!", size=11.5, color="#DC2626", weight="600", anchor="middle")
    c.footer("Note: Logical order defines query semantics; the query optimizer may physically reorder operations while preserving identical results.")
    c.save(OUT / "sql-logical-execution-order.svg")


def gen_isolation_anomalies() -> None:
    c = SvgCanvas(1020, 360, "SQL Transaction Isolation Levels vs Anomalies",
                  "Matrix mapping Read Uncommitted, Read Committed, Repeatable Read, and Serializable against Dirty Read, Non-Repeatable Read, Phantom Read, and Write Skew.")
    c.header("SQL Isolation Levels — Standard vs. PostgreSQL Reality", "Stronger isolation prevents subtle race bugs — at the cost of retries or lower concurrency", y=34)

    headers = ["Isolation Level", "Dirty Read", "Non-Repeatable Read", "Phantom Read", "Write Skew"]
    cols = [48, 286, 462, 658, 828]
    cw = [230, 168, 188, 162, 148]
    for cx, w, h in zip(cols, cw, headers):
        c.box(cx, 78, w, 36, h, [], tone="slate", rx=4, title_size=11, shadow=False)

    rows = [
        ("READ UNCOMMITTED*", ["PG behaves as RC", "Possible", "Possible", "Possible"], ["teal", "red", "red", "red"]),
        ("READ COMMITTED (PG default)", ["Prevented", "Possible", "Possible", "Possible"], ["green", "red", "red", "red"]),
        ("REPEATABLE READ (MySQL def)", ["Prevented", "Prevented", "PG: Prevented*", "PG: Possible"], ["green", "green", "green", "amber"]),
        ("SERIALIZABLE", ["Prevented", "Prevented", "Prevented", "Prevented"], ["green", "green", "green", "green"]),
    ]
    for r, (lvl, vals, tones) in enumerate(rows):
        ry = 124 + r * 48
        c.box(cols[0], ry, cw[0], 40, lvl, [], tone="blue", rx=4, title_size=10.2, shadow=False)
        for j in range(4):
            c.box(cols[j + 1], ry, cw[j + 1], 40, vals[j], [], tone=tones[j], rx=4, title_size=10, shadow=False)

    c.footer("*PostgreSQL implements Snapshot Isolation for REPEATABLE READ (blocks phantoms, allows write skew). SERIALIZABLE uses SSI — apps must retry SQLSTATE 40001!")
    c.save(OUT / "isolation-levels-anomalies.svg")


def gen_mvcc() -> None:
    c = SvgCanvas(1020, 350, "PostgreSQL MVCC Row Versions and Visibility",
                  "Shows multiple row versions with xmin and xmax transaction IDs so concurrent readers see consistent snapshots without blocking writers.")
    c.header("PostgreSQL MVCC — Readers Don't Block Writers", "UPDATE writes a new tuple version instead of overwriting in place; VACUUM reclaims dead versions", y=34)

    c.panel(36, 80, 560, 210, "Heap Page (Table: accounts, id = 1)", fill="#F8FAFC", stroke="#64748B")
    c.box(62, 118, 240, 82, "Tuple v1 (balance = 500)", ["xmin = 100  (committed)", "xmax = 105  (updated!)", "Visible to Tx < 105"], tone="amber", mono_lines=True)
    c.box(332, 118, 240, 82, "Tuple v2 (balance = 300)", ["xmin = 105  (in progress)", "xmax = 0    (live tip)", "Visible only to Tx 105"], tone="green", mono_lines=True)
    c.arrow(302, 159, 332, 159, color="#16A34A", marker="arrow-green")
    c.text(316, 242, "Dead tuples stay until autovacuum marks space reusable (bloat risk if long tx stays open!)", size=10.5, color="#475569", anchor="middle")

    c.panel(624, 80, 360, 210, "Concurrent Snapshots", fill="#EFF6FF", stroke="#2563EB")
    c.box(652, 118, 304, 58, "Tx 104 (SELECT balance)", ["Reads v1 → 500 (no lock wait!)"], tone="blue")
    c.box(652, 198, 304, 58, "Tx 105 (UPDATE -200)", ["Creates v2; commits atomically"], tone="teal")

    c.footer("Contrast: MySQL InnoDB updates rows in place and keeps OLD versions in an Undo Log (rollback segments).")
    c.save(OUT / "postgresql-mvcc-snapshots.svg")


def gen_replication() -> None:
    c = SvgCanvas(1020, 360, "Primary-Replica Database Replication Topology",
                  "Writes flow to Primary, WAL streams to Read Replicas (sync or async), with replication lag caveat for read-after-write consistency.")
    c.header("Primary–Replica Replication (Read Scaling & Failover)", "All writes hit Primary · WAL streams to Replicas · Watch out for async replication lag!", y=34)

    c.box(36, 146, 170, 68, "Spring Boot App", ["Writes → Primary", "Stale-OK Reads → Replica"], tone="slate")
    c.database(330, 130, 180, 100, "PRIMARY (RW)", "Generates WAL", tone="blue")
    c.database(680, 74, 180, 82, "Replica 1 (RO)", "Sync standby (HA)", tone="green")
    c.database(680, 200, 180, 82, "Replica 2 (RO)", "Async (Analytics/Read)", tone="teal")

    c.arrow(206, 168, 330, 168, label="Writes / RYW", label_dy=-10, marker="arrow-blue", color="#2563EB")
    c.polyline_arrow([(206, 196), (270, 196), (270, 270), (680, 250)], label="Read-only queries", label_pos=(470, 286), dashed=True, color="#0D9488", marker="arrow-green")
    c.arrow(510, 162, 680, 114, label="WAL (sync)", label_dy=-10, color="#16A34A", marker="arrow-green")
    c.arrow(510, 196, 680, 232, label="WAL (async lag!)", label_dy=-10, color="#D97706", marker="arrow-amber")

    c.badge(180, 308, "Read-your-own-writes rule: after a user updates their profile, read from PRIMARY for a brief window!", tone="amber", w=660)
    c.footer("Replication scales READS and HA — it does NOT scale write throughput (all writes still pass through one Primary).")
    c.save(OUT / "replication-topology.svg")


def gen_partition_shard() -> None:
    c = SvgCanvas(1040, 360, "Partitioning vs Sharding",
                  "Side-by-side diagram comparing vertical/horizontal table partitioning inside one database node vs sharding across independent database servers.")
    c.header("Partitioning (Single DB) vs. Sharding (Multiple DB Nodes)", "Partition first for manageability & archival; shard only when one big node truly cannot keep up", y=34)

    c.panel(30, 76, 466, 230, "Partitioning (1 Database Instance)", fill="#EFF6FF", stroke="#2563EB")
    c.database(64, 116, 120, 152, "One PG", "Server", tone="blue")
    c.box(230, 118, 240, 42, "orders_2025_q4 (Hot)", ["Range partition + small indexes"], tone="green", title_size=11)
    c.box(230, 172, 240, 42, "orders_2025_q3", ["Partition pruning skips!"], tone="teal", title_size=11)
    c.box(230, 226, 240, 42, "orders_2024 (Archive)", ["DROP TABLE instant cleanup"], tone="slate", title_size=11)
    c.arrow(184, 192, 230, 139)
    c.arrow(184, 192, 230, 193)
    c.arrow(184, 192, 230, 247)

    c.panel(528, 76, 482, 230, "Sharding (N Independent DB Nodes)", fill="#FFFBEB", stroke="#D97706")
    c.box(552, 162, 136, 56, "Shard Router", ["hash(tenant_id) % 3"], tone="amber", title_size=11, line_size=9.5, mono_lines=True)
    c.database(758, 100, 220, 56, "Shard 0 (Node A)", "tenant 0,3,6…", tone="green")
    c.database(758, 168, 220, 56, "Shard 1 (Node B)", "tenant 1,4,7…", tone="blue")
    c.database(758, 236, 220, 56, "Shard 2 (Node C)", "tenant 2,5,8…", tone="purple")
    c.arrow(688, 176, 758, 128)
    c.arrow(688, 190, 758, 196)
    c.arrow(688, 204, 758, 264)

    c.footer("Sharding pain points: cross-shard JOINs/transactions, hot celebrity keys, and resharding (mitigate with consistent hashing!).")
    c.save(OUT / "partitioning-vs-sharding.svg")


if __name__ == "__main__":
    for fn in [
        gen_er_keys, gen_normalization, gen_btree_index, gen_covering_index,
        gen_sql_exec_order, gen_isolation_anomalies, gen_mvcc, gen_replication, gen_partition_shard,
    ]:
        fn()
    print(f"Generated 9 DB SVGs in {OUT}")
