"""Write Batch 13 (Domain 18: 27 Interview Tracks) and Batch 14 (Domain 19: 14 Revision Handbooks + Assessments)."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering"

def put(rel: str, text: str) -> None:
    p = REPO / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + "\n", encoding="utf-8")

def qa(title: str, evals: str, fund: str, ans: str, ex: str, follow: str, mistakes: str, sde2: str) -> str:
    return f"""### {title}
- **What the interviewer evaluates:** {evals}
- **Fundamental explanation:** {fund}
- **Detailed answer:** {ans}
- **Practical example:** {ex}
- **Follow-up questions:** {follow}
- **Common answer mistakes:** {mistakes}
- **SDE-2-level discussion:** {sde2}
"""

# ---------------- DOMAIN 18: PRODUCT-COMPANY INTERVIEWS ----------------
put("18-Product-Company-Interviews/README.md", """
# Domain 18 — Product-Company Interview Preparation (All 27 Tracks)

> **Reasoning over memorization.** Every question uses the **8-part SDE-2 framework**: Question · What Interviewer Evaluates · Fundamental Explanation · Detailed Answer · Practical Example · Follow-Ups · Common Mistakes · SDE-2 Discussion.

## Guides Covering All 27 Tracks
- [01 — Core Java, OOP, Collections, Java Internals, JVM & Concurrency](01-core-java-oop-collections-jvm-concurrency.md)
- [02 — Spring, Spring Boot, Spring Security, REST APIs & JPA/Hibernate](02-spring-boot-security-rest-jpa.md)
- [03 — SQL & Database Internals](03-sql-and-database-internals.md)
- [04 — Microservices, Kafka & Redis](04-microservices-kafka-and-redis.md)
- [05 — Angular, TypeScript & RxJS](05-angular-typescript-and-rxjs.md)
- [06 — DSA Coding, Machine Coding, LLD & HLD Strategy](06-dsa-machine-coding-lld-and-hld.md)
- [07 — Debugging & Code Review Interviews](07-debugging-and-code-review-interviews.md)
- [08 — Project Deep Dives & Behavioral Interviews](08-project-deep-dives-and-behavioral.md)
""")

put("18-Product-Company-Interviews/01-core-java-oop-collections-jvm-concurrency.md", "# Core Java, OOP, Collections, Internals, JVM & Concurrency Interviews\n\n" + "\n".join([
    qa("Q1. Why does overriding `equals()` require overriding `hashCode()` — and what breaks inside `HashMap`?",
       "Understanding hash-based data structures vs. reciting a rule.",
       "`HashMap` maps a key to a bucket index via `hashCode()` perturbation first, and checks `equals()` only inside that bucket.",
       "If `a.equals(b)` is true with different hash codes, `put(a, v)` and `get(b)` land in different buckets — `get(b)` silently returns `null`, and `HashSet` stores duplicates!",
       "Two `new EmployeeKey(\"T1\", 101)` keys without `hashCode()` lose lookups. Using a Java 21 `record` auto-generates both consistently.",
       "Can two unequal objects share a hashCode? Why use immutable keys? What happens when chain length >= 8 in JDK 8+?",
       "Saying 'HashMap fails to compile' or 'equals and hashCode must always be unique.'",
       "Explain JDK 8+ treeification (`TREEIFY_THRESHOLD=8`, `MIN_TREEIFY_CAPACITY=64`) mitigating hash-flooding DoS (`O(k)` → `O(log k)`), and why Hibernate entities shouldn't use Lombok `@Data` for `equals`/`hashCode`."),
    qa("Q2. Does `volatile` make `count++` thread-safe in Java?",
       "JMM visibility vs. compound atomicity mastery.",
       "`volatile` guarantees visibility and prevents reordering around that variable via happens-before edges — it provides NO mutual exclusion.",
       "`count++` compiles into 3 operations (read, add 1, write). Two threads can read the same value simultaneously and overwrite each other (lost update!).",
       "Use `AtomicInteger.incrementAndGet()` (CAS loop) or `LongAdder` under high multi-core write contention.",
       "When *is* `volatile` sufficient? (Single writer flag / DCL Singleton reference!) What CPU instruction backs `AtomicInteger`?",
       "Assuming `volatile` works like a lightweight `synchronized` lock.",
       "Contrast `AtomicLong` CAS spin overhead vs `LongAdder` striped cells under 64-core hot counters, and explain DCL failure without `volatile`."),
    qa("Q3. When should you use Virtual Threads (JDK 21) vs. Platform Thread Pools?",
       "Modern Java concurrency judgment (not hype!).",
       "Virtual threads are cheap JVM-scheduled M:N threads that unmount from carrier OS threads during blocking I/O.",
       "Ideal for high-concurrency blocking REST/DB/HTTP services. Useless for CPU-bound math loops (still limited by physical CPU cores!).",
       "Spring Boot `spring.threads.virtual.enabled=true` lets clean synchronous `RestClient`/JDBC code scale to thousands of concurrent requests.",
       "What causes Virtual Thread pinning in JDK 21? Should you pool Virtual Threads? How do you protect PostgreSQL from 10k concurrent queries?",
       "Saying 'Virtual Threads replace async AND make CPU loops faster' or wrapping them in `Executors.newFixedThreadPool`.",
       "Highlight `synchronized` + blocking I/O pinning in JDK 21 (prefer `ReentrantLock`, fixed in JDK 24 JEP 491) and adding a `Semaphore` / HikariCP bulkhead so virtual threads don't overwhelm downstream DBs."),
    qa("Q4. Why does a Java container with `-Xmx1g` get OOMKilled (`exit 137`) inside a 1.1 GB Kubernetes pod?",
       "Real production JVM memory debugging.",
       "The JVM allocates significant off-heap native memory beyond the Java Heap.",
       "Total RSS = Heap + Metaspace + Thread Stacks (`threads × -Xss`) + Code Cache + Direct ByteBuffers (Netty/NIO) + GC metadata.",
       "Set `-XX:MaxRAMPercentage=70.0` (leaving ~30% headroom for native memory) and monitor container RSS + GC logs.",
       "How do you diagnose a Java memory leak vs. native memory leak? Explain G1GC humongous regions.",
       "Assuming `Heap == Container Memory`.",
       "Walk through capturing a heap dump (`-XX:+HeapDumpOnOutOfMemoryError` or `jcmd`) into Eclipse MAT Dominator Tree — and remember **never** restart first if capturing forensic state!"),
]))

put("18-Product-Company-Interviews/02-spring-boot-security-rest-jpa.md", "# Spring, Boot, Security, REST & JPA/Hibernate Interviews\n\n" + "\n".join([
    qa("Q1. Why did `@Transactional(REQUIRES_NEW)` silently fail when called from another method in the same `@Service`?",
       "Understanding Spring AOP proxy mechanics.",
       "Spring wraps beans in CGLIB/JDK proxies; advice executes only when calls enter **through the proxy**.",
       "Calling `this.innerMethod()` jumps directly into the target instance, bypassing `TransactionInterceptor` completely!",
       "Extract `innerMethod()` into a separate `AuditLogService` bean injected via constructor.",
       "Why do `private`/`final` methods also ignore `@Transactional`? Why doesn't `@Transactional` roll back checked exceptions by default?",
       "Adding `@EnableAspectJAutoProxy` randomly or blaming Hibernate.",
       "Discuss the hidden HikariCP **2-connection deadlock risk** of `REQUIRES_NEW` under pool saturation and compare with Transactional Outbox."),
    qa("Q2. How do you detect and fix the Hibernate N+1 query problem in a paginated REST API?",
       "Production ORM competence.",
       "Lazy `@ManyToOne`/`@OneToMany` associations trigger 1 parent query + N extra child queries inside loops/mappers.",
       "For read APIs with pagination, prefer a **JPQL DTO Projection** (`SELECT new ...`) or `@EntityGraph` on to-one relations — never `JOIN FETCH` on a `@OneToMany` collection with `Pageable` (loads whole table into memory!).",
       "Assert exact SQL statement count in Testcontainers integration tests and disable `spring.jpa.open-in-view=false`!",
       "Difference between L1 and L2 cache? Why does `GenerationType.IDENTITY` disable Hibernate JDBC insert batching?",
       "Setting every relationship to `FetchType.EAGER` (causes massive Cartesian joins & worse performance!).",
       "Explain OSIV masking N+1 bugs while holding pooled connections open through Jackson JSON serialization."),
    qa("Q3. How do you design secure JWT authentication with logout/revocation in an Angular + Spring Boot app?",
       "End-to-end AppSec maturity.",
       "JWTs are signed stateless tokens — once issued, they stay valid until `exp` unless rotated/revoked.",
       "Use **short-lived Access JWT (5–15 min)** kept in Angular memory (Signal) + **opaque rotating Refresh Token** in `HttpOnly; Secure; SameSite` cookie whose SHA-256 hash lives in PostgreSQL (`family_id` reuse detection!).",
       "On `401`, Angular's single-flight interceptor calls `/auth/refresh` once, queuing parallel requests.",
       "Why not store JWTs in `localStorage`? How do you protect `/auth/refresh` from CSRF? OAuth2 Authorization Code + PKCE?",
       "Saying 'Just put a 7-day JWT in localStorage and delete it on logout.'",
       "Address compromised-token revocation (`jti` Redis denylist for high-security domains), JWKS key rotation (`kid`), and IDOR enforcement inside SQL queries."),
]))

put("18-Product-Company-Interviews/03-sql-and-database-internals.md", "# SQL & Database Internals Interviews\n\n" + "\n".join([
    qa("Q1. Given index `(tenant_id, status, created_at)`, which queries use it efficiently and why?",
       "B-Tree leftmost-prefix intuition.",
       "Composite B-tree keys sort lexicographically left-to-right.",
       "Filtering `tenant_id` (eq) + `status` (eq) + `created_at` (range) hits the full index cleanly! Filtering `status` alone usually cannot seek efficiently.",
       "Always order composite indexes: **Equality columns first, range/sort column last** (and include payload cols via `INCLUDE` for covering index-only scans!).",
       "Why might PostgreSQL still pick a `Seq Scan` even when an index exists? (`low selectivity / tiny table / stale stats`).",
       "Saying 'create an index on every column' (hurts writes, VACUUM, RAM cache!).",
       "Mention partial unique indexes (`WHERE deleted_at IS NULL`), functional indexes (`LOWER(email)`), and why PG doesn't auto-index Foreign Keys."),
    qa("Q2. How does PostgreSQL MVCC differ from MySQL InnoDB, and what happens if a transaction stays idle open?",
       "Deep RDBMS internals beyond CRUD.",
       "Both implement MVCC so readers don't block writers, using different version-storage designs.",
       "PostgreSQL writes a **new tuple version** into heap pages (`xmin`/`xmax`) and relies on `autovacuum` to reclaim dead tuples. InnoDB updates in place and stores old versions in an **Undo Log**.",
       "A forgotten `idle in transaction` session pins the oldest snapshot → `autovacuum` cannot clean dead rows → table bloat & slow scans!",
       "Difference between `READ COMMITTED` vs `REPEATABLE READ` (write skew!)? How does `SERIALIZABLE` SSI handle conflicts?",
       "Confusing MVCC snapshots with table locks.",
       "Explain `idle_in_transaction_session_timeout`, MySQL gap/next-key locks vs PG snapshot isolation, and keyset vs `OFFSET` pagination."),
]))

put("18-Product-Company-Interviews/04-microservices-kafka-and-redis.md", "# Microservices, Kafka & Redis Interviews\n\n" + "\n".join([
    qa("Q1. How do you prevent losing or duplicating events when saving to PostgreSQL and publishing to Kafka?",
       "Mastery of the dual-write problem.",
       "PostgreSQL and Kafka cannot participate in a single native atomic commit.",
       "Use the **Transactional Outbox** pattern: write domain row + `outbox_events` row in **one local PG `@Transactional`**. A relay (`SKIP LOCKED` poller or Debezium CDC) publishes to Kafka at-least-once. Consumers deduplicate via `processed_events(event_id PK)` inside their own DB tx!",
       "Order creation guarantees the `OrderCreated` event publishes even if Kafka goes down for 20 minutes!",
       "Why isn't `@TransactionalEventListener(AFTER_COMMIT)` alone safe enough? What happens to poison-pill events?",
       "Writing `repo.save(order); kafka.send(event);` inside `@Transactional`.",
       "Compare poller latency/load vs Debezium CDC ops complexity, and design Dead Letter Topic (DLT) retry + replay runbooks."),
    qa("Q2. Explain Kafka ordering guarantees, consumer rebalancing, and what happens if you have 6 consumers for 3 partitions.",
       "Real Kafka operational understanding.",
       "Kafka orders messages strictly within **one partition**, never globally across a topic.",
       "Inside one consumer group, each partition assigns to **at most 1 consumer** → 3 consumers work, **3 sit completely idle**! Key messages by `orderId` for per-order ordering.",
       "Scaling throughput requires increasing partitions (careful: changing partition count breaks key hashing for future messages!).",
       "How to avoid duplicate processing during consumer rebalance? Cooperative sticky assignor? `acks=all` + `min.insync.replicas=2`?",
       "Claiming Kafka gives global FIFO ordering across all partitions.",
       "Discuss offset commit *after* durable DB processing, hot-key partition skew, and separate priority topics (`otp` vs `promo`) for bulkhead isolation."),
    qa("Q3. How do you prevent Redis cache stampede, penetration, and avalanche?",
       "Production caching maturity.",
       "Naive cache-aside turns Redis misses/expirations into sudden DB-killing floods.",
       "Stampede (hot key expires → single-flight lock / early refresh); Penetration (missing IDs → negative short-TTL cache or Bloom filter); Avalanche (synchronized expiry → TTL jitter!).",
       "Never cache mutable bank balances for debit checks — reserve Redis for read-heavy catalog, sessions, rate limits, and timelines!",
       "Why isn't Redis `SET NX` alone a 100% safe lock for money transfers?",
       "Assuming Redis is persistent like PostgreSQL by default.",
       "Explain Redis failover + GC pause breaking naive distributed locks without DB fencing tokens / unique constraints."),
]))

put("18-Product-Company-Interviews/05-angular-typescript-and-rxjs.md", "# Angular, TypeScript & RxJS Interviews\n\n" + "\n".join([
    qa("Q1. Compare `switchMap`, `mergeMap`, `concatMap`, and `exhaustMap` with real UI scenarios.",
       "Practical RxJS fluency beyond memorizing names.",
       "All four flatten nested inner Observables — they differ in how they handle overlapping emissions.",
       "`switchMap` cancels old (typeahead search); `exhaustMap` ignores new while busy (login/payment submit!); `concatMap` queues strictly in order; `mergeMap` runs all concurrently.",
       "Using `switchMap` for search ensures a slow response for `\"ja\"` never overwrites fresh results for `\"java\"`!",
       "Where must `catchError` sit so the outer stream stays alive? How do you avoid subscription leaks?",
       "Nesting `.subscribe()` inside `.subscribe()` or using `mergeMap` on a Pay button!",
       "Contrast RxJS for async event coordination vs Angular **Signals** (`computed`, `effect`) for synchronous UI state."),
    qa("Q2. How do `Default`, `OnPush`, and Zoneless change detection differ — and why does `items.push()` break `OnPush`?",
       "Angular runtime internals.",
       "`OnPush` skips checking a subtree unless input references change, an event fires inside it, an `async` pipe emits, or a read Signal updates.",
       "`items.push(x)` mutates the existing array **reference**, so Angular sees `oldRef === newRef` and skips re-rendering! Always assign a new reference (`[...items, x]`) or update a Signal (`items.update(...)`).",
       "Moving to `OnPush` + Signals removes unnecessary DOM checks and prepares cleanly for **Zoneless** Angular (dropping Zone.js!).",
       "Why avoid heavy method calls inside HTML templates? When should you use `track item.id` in `@for`?",
       "Calling `ChangeDetectorRef.detectChanges()` blindly everywhere as a band-aid.",
       "Discuss bundle savings, cleaner async/await stack traces, and keeping Signal stores immutable."),
]))

put("18-Product-Company-Interviews/06-dsa-machine-coding-lld-and-hld.md", "# DSA, Machine Coding, LLD & HLD Interview Strategy\n\n" + "\n".join([
    qa("Q1. How do you stand out in a DSA coding round when you get stuck mid-problem?",
       "Structured reasoning under pressure.",
       "Interviewers evaluate *problem-solving process*, not silent perfection.",
       "Restate constraints → check negatives/duplicates/empty → state brute force + bottleneck → narrate 1–2 candidate data structures → trace examples by hand → write clean code → dry run edge cases.",
       "Recognizing 'negative numbers break sliding window' immediately pivots you to Prefix Sum + `HashMap`!",
       "How to turn a passing brute force into optimal step-by-step?",
       "Jumping straight into coding silently without clarifying constraints or testing edge cases.",
       "Keep calm, ask targeted clarifying questions, and write bug-free readable Java (no clever unreadable one-liners!)."),
    qa("Q2. What separates a strong SDE-2 LLD / Machine Coding submission from a mediocre one?",
       "OO design, extensibility, concurrency & testability.",
       "Clean boundaries, explicit invariants, minimal justified patterns, and working edge/concurrency tests.",
       "Avoid god classes AND avoid over-engineering 20 empty interfaces. Inject `Clock`, lock per entity/key (not globally), enforce state transitions, and cover 1 race-condition test!",
       "See [11-LLD/](../11-LLD/README.md) and [LldCoreSystemsSuite.java](../coding-practice/solutions/machine-coding/LldCoreSystemsSuite.java).",
       "How does your in-memory design evolve when running across 5 Kubernetes pods?",
       "Hardcoding pricing/matching `if/else` chains or forgetting concurrency on ticket/spot reservation.",
       "Call out exact DB constraints (`UNIQUE(show_id, seat_id)`, atomic conditional `UPDATE`) bridging LLD → production."),
    qa("Q3. How do you drive a 45-minute SDE-2 HLD interview without running out of time?",
       "Ownership, trade-off clarity & bottleneck focus.",
       "Structure beats drawing 40 random AWS icons!",
       "5m FR/NFR → 5m key capacity math → 5m API + DB schema → 15m clean architecture (read + write paths) → 10m deep dive on 2 hardest bottlenecks → 5m security/failures/trade-offs.",
       "Saying *'Redis speeds reads, so let's add cache-aside with TTL jitter — and NOT cache balances for debit checks'* scores far higher than buzzwords!",
       "How do you adapt the design at 10× traffic or multi-region failover?",
       "Adding Kafka/Cassandra/Kubernetes before clarifying whether you even have 10 RPS or 100k RPS.",
       "Explicitly state **revisit triggers** (*'At this scale a single PG primary suffices; at >10k writes/sec I'd shard by tenant_id'*)."),
]))

put("18-Product-Company-Interviews/07-debugging-and-code-review-interviews.md", "# Debugging & Code Review Interviews\n\n" + "\n".join([
    qa("Q1. Walk me through debugging a Spring Boot API whose p95 jumped from 120ms to 6 seconds after a release.",
       "Real production triage discipline.",
       "Hypothesis-driven narrowing beats random restarts or guessing.",
       "1) Check blast radius & recent deploy/migration diff. 2) Check Metrics/Traces (which span slowed: app CPU, GC pause, HikariCP pending, or SQL?). 3) Inspect `pg_stat_activity` + `EXPLAIN` or thread dump (`jcmd Thread.print`). 4) Mitigate fast (rollback/flag), then prove root cause & add regression alert/test!",
       "Often it's a missing index on a new filter, an N+1 introduced in a mapper, or an HTTP client lacking a timeout inside `@Transactional`.",
       "What forensic data must you capture *before* restarting a pod?",
       "Immediately saying 'restart the server' or 'double the pod replicas/Hikari pool.'",
       "Distinguish symptom mitigation from systemic prevention in a blameless RCA."),
    qa("Q2. How do you approach a live Code Review interview round?",
       "Prioritizing real risk over formatting nitpicks.",
       "Start with highest blast-radius risks first: **Correctness → Security/IDOR → Data/Tx/Concurrency → Reliability/Timeouts → Tests → Readability**.",
       "State *exact risk*, *concrete scenario breaking it*, and *minimal fix* — label optional polish as `nit:`.",
       "Practice on [DBG-01 Five Production Bugs](../coding-practice/debugging/01-five-production-bugs.md) and [how-to-review-code.md](../question-skills/how-to-review-code.md).",
       "How do you handle an author who pushes back on a blocking security concern?",
       "Listing 10 variable-renaming nits while missing an SQL injection or double-debit race condition!",
       "Frame feedback around concrete user/business risk and shared standards, never ego."),
]))

put("18-Product-Company-Interviews/08-project-deep-dives-and-behavioral.md", "# Project Deep Dives & Behavioral Interviews (SDE-2)\n\n" + "\n".join([
    qa("Q1. 'Tell me about the most technically challenging feature or outage you owned end to end.'",
       "Ownership, depth, judgment & honesty.",
       "Use **STAR + Technical Trade-Offs** (Situation → Task → Action [architecture + options rejected!] → Result [verified real metrics only!] → Lesson).",
       "Pick a project where you drove design decisions, hit a non-trivial bug/scale/concurrency constraint, chose between 2+ options, and verified the outcome with tests/monitoring.",
       "Anchor on real production stories — backed up conceptually by Projects 1–6 in [17-Real-World-Projects/](../17-Real-World-Projects/README.md).",
       "What would you redesign differently today? What went wrong? Who pushed back and how did you align?",
       "Saying 'we built...' everywhere without clarifying **your specific decisions**, or fabricating benchmark numbers!",
       "Own mistakes candidly — product companies LOVE engineers who run honest blameless RCAs and upgrade systemic guardrails."),
    qa("Q2. Common SDE-2 Behavioral Prompts Checklist",
       "Collaboration, conflict resolution, ambiguity & prioritization.",
       "Prepare 4–5 authentic, verified real stories covering: (1) tough production bug/incident, (2) architectural disagreement resolved with data, (3) pushing back on unsafe deadline/scope, (4) mentoring/unblocking a peer, (5) delivering through ambiguous requirements.",
       "Keep answers crisp (**2–3 minutes**), lead with the core tension & decision, avoid blaming teammates, and end with concrete impact/guardrail.",
       "Practice saying each story aloud without notes — cut filler and highlight trade-offs!",
       "Expect deep probing follow-ups ('Why didn't you pick option B? What metrics did you watch on rollout?').",
       "Rambling for 8 minutes or reciting generic 'I work too hard' clichés.",
       "Show **ownership beyond your ticket**: metrics, alerts, rollback plans, tests, and team enablement."),
]))

# ---------------- DOMAIN 19: 14 REVISION HANDBOOKS ----------------
put("19-Revision/README.md", """
# Domain 19 — Revision Handbooks (All 14 Quick-Reference Guides)

> Designed for **active recall** at Day 1 → Day 3 → Day 7 → Day 21 → Day 45! Cover the right column, answer aloud, and jump straight to the deep domain note whenever you hesitate.

1. [01 — Java Handbook](01-java-handbook.md)
2. [02 — Spring Framework Handbook](02-spring-handbook.md)
3. [03 — Spring Boot & JPA Handbook](03-spring-boot-handbook.md)
4. [04 — Spring Security Handbook](04-spring-security-handbook.md)
5. [05 — SQL & Database Handbook](05-sql-handbook.md)
6. [06 — Angular & TypeScript Handbook](06-angular-handbook.md)
7. [07 — DSA Handbook](07-dsa-handbook.md)
8. [08 — Microservices Handbook](08-microservices-handbook.md)
9. [09 — LLD Handbook](09-lld-handbook.md)
10. [10 — HLD Handbook](10-hld-handbook.md)
11. [11 — Testing Handbook](11-testing-handbook.md)
12. [12 — DevOps & Cloud Handbook](12-devops-handbook.md)
13. [13 — Application Security Handbook](13-security-handbook.md)
14. [14 — Product-Company Interviews Handbook](14-product-interviews-handbook.md)
""")

HANDBOOKS = {
    "01-java-handbook.md": ("Java 21 Quick Revision", [
        ("String vs StringBuilder vs StringBuffer", "Immutable/pooled vs mutable fast (default in loops!) vs synchronized legacy."),
        ("`HashMap` JDK 8–21", "`h^(h>>>16)`, `(n-1)&h`, load factor `0.75`, treeify at chain ≥ 8 & cap ≥ 64, untreeify at 6."),
        ("`equals` & `hashCode`", "Equal objects MUST share hashCode; never use mutable keys or Lombok `@Data` on JPA entities."),
        ("`volatile` vs `Atomic*` vs `ReentrantLock`", "Visibility+ordering vs lock-free CAS vs timed/interruptible/fair lock (no VT pinning!)."),
        ("JVM Memory", "Heap (objects, String Pool) + Metaspace (native class metadata) + Stacks (per-thread). Size `-XX:MaxRAMPercentage=70.0`!"),
        ("Virtual Threads (JDK 21)", "Scale blocking I/O (not CPU!). Never pool. Avoid `synchronized` around I/O."),
    ], "../01-Core-Java/README.md"),
    "02-spring-handbook.md": ("Spring Framework Quick Revision", [
        ("`BeanFactory` vs `ApplicationContext`", "Lazy minimal vs eager singletons + events + AOP + i18n."),
        ("Injection choice", "**Constructor injection** (immutable `final`, testable) — never field `@Autowired`."),
        ("Bean scopes", "`singleton` (default — NO mutable request state!) vs `prototype` (no `@PreDestroy`)."),
        ("Proxy wrapping phase", "`BeanPostProcessor.postProcessAfterInitialization()` (JDK Dynamic Proxy vs CGLIB)."),
        ("Self-invocation trap", "`this.method()` bypasses proxy — `@Transactional`, `@Async`, `@PreAuthorize` silently skipped!"),
    ], "../04-Spring-Framework/README.md"),
    "03-spring-boot-handbook.md": ("Spring Boot, JPA & Transactions Quick Revision", [
        ("Auto-config", "`AutoConfiguration.imports` + `@ConditionalOn*` — inspect with `--debug`."),
        ("Must-set prod YAML", "`open-in-view: false`, `ddl-auto: validate`, `shutdown: graceful`, `max-page-size: 100`."),
        ("N+1 fixes", "DTO projections (best w/ pagination!), `JOIN FETCH`, `@EntityGraph`, `@BatchSize`."),
        ("`IDENTITY` vs `SEQUENCE`", "`IDENTITY` disables JDBC batch inserts in Hibernate — use `SEQUENCE` for bulk PG writes!"),
        ("`@Transactional` rules", "Rolls back unchecked only by default; keep HTTP/Kafka calls **outside** DB tx!"),
    ], "../05-Spring-Boot/README.md"),
    "04-spring-security-handbook.md": ("Spring Security 6 Quick Revision", [
        ("`401` vs `403`", "Unauthenticated vs authenticated-but-forbidden."),
        ("`hasRole` vs `hasAuthority`", "`hasRole('ADMIN')` checks `ROLE_ADMIN`; `hasAuthority` matches exact string."),
        ("JWT + Refresh", "Short access JWT in memory + opaque rotating refresh token in `HttpOnly; Secure; SameSite` cookie (SHA-256 hashed in DB!)."),
        ("OAuth2 SPA flow", "Authorization Code + **PKCE** (never Implicit Flow!)."),
        ("IDOR defense", "Verify owner / `tenant_id` inside SQL query — role checks alone are NOT enough!"),
    ], "../06-Spring-Security/README.md"),
    "05-sql-handbook.md": ("SQL & Database Internals Quick Revision", [
        ("Logical exec order", "FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT."),
        ("`ROW_NUMBER` / `RANK` / `DENSE_RANK`", "1,2,3 / 1,1,3 (gap) / 1,1,2 (no gap)."),
        ("`NOT IN` + `NULL` trap", "Returns 0 rows — always use **`NOT EXISTS`**!"),
        ("Composite index order", "Equality columns first, range/sort last (+ `INCLUDE` for covering index-only scan)."),
        ("PG vs MySQL", "PG: heap tuples + `autovacuum` + no auto FK index + transactional DDL. MySQL: clustered PK + Undo Log + gap locks."),
        ("Redis pitfalls", "Stampede (single-flight), penetration (negative cache/Bloom), avalanche (TTL jitter)."),
    ], "../03-Database-Engineering/README.md"),
    "06-angular-handbook.md": ("Angular 19+ & TypeScript Quick Revision", [
        ("TS safety", "`strict: true`, discriminated unions, type guards, `unknown` over `any`."),
        ("Flattening operators", "`switchMap` (search/cancel), `exhaustMap` (submit/ignore dups), `concatMap` (order), `mergeMap` (parallel)."),
        ("Signals vs RxJS", "Signals for synchronous UI/derived state (`computed`); RxJS for async event streams."),
        ("`OnPush` rule", "Never mutate arrays/objects in place — always replace reference / update Signal!"),
        ("Security", "Tokens out of `localStorage`, no unsafe `bypassSecurityTrust*`, guards are UX only!"),
    ], "../08-Angular/README.md"),
    "07-dsa-handbook.md": ("DSA Pattern Quick Revision", [
        ("Subarray sum w/ negatives", "Prefix sum + `HashMap` seeded with `(0, 1)`."),
        ("Positive subarray / unique window", "Two pointers / Sliding window (`O(n)`)."),
        ("Monotonic answer (`F…F T…T`)", "Binary search on answer (`lo + (hi - lo)/2`)."),
        ("Next greater / Histogram", "Monotonic Stack (`ArrayDeque`)."),
        ("Top-K largest", "Size-`k` MIN-heap (`O(n log k)`)."),
        ("Shortest path", "BFS (unweighted) · Dijkstra (non-neg weights) · Bellman-Ford (neg edges)."),
        ("Greedy trap", "Always test counterexample (e.g., Coin Change `[1,3,4], target=6`)!"),
    ], "../02-DSA/README.md"),
    "08-microservices-handbook.md": ("Microservices & Distributed Systems Quick Revision", [
        ("Start simple", "Modular monolith first; extract services for scale, team autonomy, or fault isolation."),
        ("Dual-write fix", "**Transactional Outbox** (`orders` + `outbox_events` in 1 local PG tx) + relay/CDC."),
        ("Kafka guarantees", "Ordered per **partition** only; at-least-once ⇒ idempotent consumer (`processed_events` PK) + DLT."),
        ("Resilience order", "Timeout → Bounded Retry + Backoff + Jitter (idempotent!) → Circuit Breaker → Bulkhead → Rate Limit."),
        ("Observability", "Metrics (when) + Traces `traceparent` (which hop) + Structured JSON logs (why)."),
    ], "../07-Microservices/README.md"),
    "09-lld-handbook.md": ("LLD Quick Revision", [
        ("Default patterns", "Strategy (swap policies), State (strict lifecycles), Adapter (wrap SDKs), Observer (events)."),
        ("Deadlock prevention", "Sort lock keys/IDs deterministically before acquiring multiple locks!"),
        ("Double-booking fix", "Per-slot atomic lock in memory; `UNIQUE` constraint + atomic conditional `UPDATE` in PG."),
        ("Testability", "Inject `Clock` interface — zero `Thread.sleep()` flaky tests!"),
    ], "../11-LLD/README.md"),
    "10-hld-handbook.md": ("HLD / System Design Quick Revision", [
        ("CAP / PACELC", "Partition → C or A; Else → Latency vs Consistency (banking = CP, feeds = AP)."),
        ("Scaling ladder", "Query/Index → Pool/Cache → Vertical → Read Replicas → Partition → Shard."),
        ("Flash-sale spikes", "CDN + Virtual Waiting Room + Redis TTL hold + PG `UNIQUE` truth."),
        ("Instagram celebrity", "Hybrid fan-out (push normal, pull celebrity)."),
        ("Distributed Rate Limit", "Redis Cluster + atomic **Lua script** (Token Bucket / Sliding Window Counter)."),
    ], "../12-HLD-System-Design/README.md"),
    "11-testing-handbook.md": ("Testing Quick Revision", [
        ("Unit vs IT", "JUnit 5 + Mockito (ms) vs `@WebMvcTest` / **Testcontainers PostgreSQL** (never trust H2 for PG!)."),
        ("Angular", "`HttpTestingController` + DOM behavior tests + focused Playwright E2E journeys."),
        ("Security tests", "Always test `401` anonymous, `403` wrong role, and cross-user/tenant **IDOR denial**!"),
    ], "../13-Testing/README.md"),
    "12-devops-handbook.md": ("DevOps & Cloud Quick Revision", [
        ("Dockerfile", "Multi-stage, JRE 21 Alpine, non-root `USER`, `MaxRAMPercentage=70.0`, dep layer cached first."),
        ("K8s probes", "Liveness = JVM alive (no DB check!); Readiness = dependencies ready."),
        ("Migrations", "Expand-and-Contract for zero-downtime rolling deploys."),
        ("AWS VPC", "ALB in public subnet; ECS/EKS in private app subnet; RDS Multi-AZ in isolated private subnet."),
    ], "../14-DevOps-Cloud/README.md"),
    "13-security-handbook.md": ("Application Security Quick Revision", [
        ("#1 API risk", "A01 Broken Access Control / IDOR — enforce ownership/tenant in SQL."),
        ("Passwords", "Argon2id or BCrypt (10–12). Never plain SHA-256 / AES."),
        ("Webhooks", "HMAC-SHA256 + timestamp window + `MessageDigest.isEqual` constant-time check."),
        ("SSRF", "Allowlist domains, block private/link-local/IMDS (`169.254.169.254`), enforce IMDSv2."),
    ], "../15-Security/README.md"),
    "14-product-interviews-handbook.md": ("Product-Company Interview Readiness Checklist", [
        ("SDE-2 signals", "Proactive clarification · internal depth · 2+ options & trade-offs · edge/failure/security awareness."),
        ("Before every DSA", "Clarify empty, negatives, duplicates, sorted, constraints, overflow, mutation."),
        ("Before every Backend/HLD", "AuthN/Z, IDOR, idempotency, tx boundary, timeouts, retries, observability, revisit trigger."),
        ("Behavioral", "5 real STAR stories with *your* specific decisions, honest mistakes, and verified metrics."),
    ], "../18-Product-Company-Interviews/README.md"),
}

for fname, (title, rows, deep_link) in HANDBOOKS.items():
    table = "\n".join(f"| **{k}** | {v} |" for k, v in rows)
    put(f"19-Revision/{fname}", f"""
# {title}

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
{table}

- **Deep Dive Reference:** [Open Full Domain Guide]({deep_link})
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
""")

# ---------------- ASSESSMENTS SUITE ----------------
put("assessments/domain-assessments/01-core-checkpoints.md", """
# Domain Checkpoints (Self-Grade 1–4)

Score honestly: `1` = recognition only · `2` = happy path only · `3` = working & explained · `4` = SDE-2 ready.

1. **Core Java:** Draw `HashMap.put()` step-by-step and explain JDK 21 Virtual Thread pinning. *(Deep: [01-Core-Java](../../01-Core-Java/README.md))*
2. **DSA:** Solve Subarray Sum Equals `K` (with negatives) and Daily Temperatures cold with dry runs. *(Deep: [02-DSA](../../02-DSA/README.md))*
3. **Database:** Write a `LEFT JOIN` keeping empty departments + `DENSE_RANK` top-2 query + composite index ordering rule. *(Deep: [03-Database-Engineering](../../03-Database-Engineering/README.md))*
4. **Spring/Boot/JPA:** Explain bean proxy wrapping, self-invocation, N+1 fixes, and why `IDENTITY` blocks batch inserts. *(Deep: [05-Spring-Boot](../../05-Spring-Boot/README.md))*
5. **Security:** Trace Access JWT + Refresh rotation + reuse detection + IDOR prevention. *(Deep: [06-Spring-Security](../../06-Spring-Security/README.md))*
6. **Angular:** Explain `switchMap` vs `exhaustMap`, Signals vs RxJS, and why `push()` fails `OnPush`. *(Deep: [08-Angular](../../08-Angular/README.md))*
7. **Microservices:** Draw Transactional Outbox + idempotent Kafka consumer + Saga compensation. *(Deep: [07-Microservices](../../07-Microservices/README.md))*
""")

put("assessments/coding-assessments/01-timed-screening-sets.md", """
# Timed Coding Assessment Sets

| Set | Time Box | Problems | Pass Criteria |
|---|---:|---|---|
| **Set A (Java + Collections)** | 60 min | [JF-01 String Compression](../../coding-practice/java-fundamentals/01-string-compression-and-pool.md) + [COL-01 LRU Cache](../../coding-practice/collections/01-lru-cache-and-top-k-frequent.md) | Clean Java, edge cases, exact complexity |
| **Set B (Concurrency + Streams)** | 60 min | [STR-01 Analytics](../../coding-practice/streams/01-employee-analytics-pipelines.md) + [CON-01 Bounded Queue](../../coding-practice/concurrency/01-bounded-blocking-queue-and-deadlock-fix.md) | Zero race bugs, `while` guards, exact `BigDecimal` |
| **Set C (SQL + Debugging)** | 45 min | [SQL-01 Ranking & Dedup](../../coding-practice/sql/01-employee-analytics-and-dedup.md) + [DBG-01 Five Bugs](../../coding-practice/debugging/01-five-production-bugs.md) | NULL-safe SQL, all 5 prod bugs nailed |
| **Set D (Machine Coding)** | 90 min | [MC-01 Rate Limiter & Parking Lot](../../coding-practice/machine-coding/01-rate-limiter-and-parking-lot.md) | Strategy, per-key lock, fake `Clock` tests |
""")

put("assessments/cumulative-assessments/01-fullstack-sde2-scenario.md", """
# Cumulative Assessment — Full-Stack SDE-2 Production Scenario

## Prompt (90 Minutes, Closed Notes)
Design and debug an **Employee Salary Export & Department Transfer** feature serving 50k employees on **Angular 19 + Spring Boot 3.4 + Spring Security 6 + PostgreSQL 16**:
1. **API & Security:** Define exact endpoints, DTOs, RBAC + IDOR rules, and error `ProblemDetail` payloads.
2. **Database:** Design `employees`, `departments`, `export_jobs`, and `audit_logs` DDL + indexes + partial unique email constraint.
3. **Concurrency & Reliability:** Prevent concurrent transfer overwrites (`@Version`) and keep slow CSV exports **async** (no request thread/DB pool starvation!).
4. **Angular UI:** Specify Signals + RxJS pipeline handling debounced search, single-flight JWT refresh, polling export status, and `OnPush` updates.
5. **Testing & Ops:** List exact JUnit 5, Testcontainers PG, negative security, Playwright E2E tests, Docker/K8s probes, and alerts.

*(Cross-check your design against [Project 1](../../17-Real-World-Projects/01-employee-management/README.md) and [Domain 09](../../09-Full-Stack-Architecture/04-complete-employee-request-flow.md).)*
""")

put("assessments/mock-interviews/01-sde2-mock-rubric.md", """
# SDE-2 Mock Interview Script & Grading Rubric (4 Rounds)

| Round | Duration | Focus | Strong Hire (`4/4`) Signal |
|---|---:|---|---|
| **1. DSA Coding** | 45 min | 1–2 Medium Java problems | Clarifies constraints fast, derives optimal approach cleanly, dry runs edge cases, bug-free Java |
| **2. LLD / Machine Coding** | 60 min | Random pick from `11-LLD/` | Clean SRP/Strategy/State boundaries, thread-safe per-key locking, deterministic unit tests |
| **3. HLD / System Design** | 45 min | Random pick from `12-HLD-System-Design/` | Drives FR/NFR/math, picks right DB, nails 2 bottlenecks, defends trade-offs & failures |
| **4. Deep Dive + Behavioral** | 45 min | 1 real project + 3 STAR prompts | Clear personal ownership, honest trade-offs, prod debugging rigor, zero buzzword fluff |
""")

print("Batch 13 & 14 written cleanly (Domain 18, Domain 19, Assessments).")
