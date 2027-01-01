# Core Java, OOP, Collections, Internals, JVM & Concurrency Interviews

### Q1. Why does overriding `equals()` require overriding `hashCode()` — and what breaks inside `HashMap`?
- **What the interviewer evaluates:** Understanding hash-based data structures vs. reciting a rule.
- **Fundamental explanation:** `HashMap` maps a key to a bucket index via `hashCode()` perturbation first, and checks `equals()` only inside that bucket.
- **Detailed answer:** If `a.equals(b)` is true with different hash codes, `put(a, v)` and `get(b)` land in different buckets — `get(b)` silently returns `null`, and `HashSet` stores duplicates!
- **Practical example:** Two `new EmployeeKey("T1", 101)` keys without `hashCode()` lose lookups. Using a Java 21 `record` auto-generates both consistently.
- **Follow-up questions:** Can two unequal objects share a hashCode? Why use immutable keys? What happens when chain length >= 8 in JDK 8+?
- **Common answer mistakes:** Saying 'HashMap fails to compile' or 'equals and hashCode must always be unique.'
- **SDE-2-level discussion:** Explain JDK 8+ treeification (`TREEIFY_THRESHOLD=8`, `MIN_TREEIFY_CAPACITY=64`) mitigating hash-flooding DoS (`O(k)` → `O(log k)`), and why Hibernate entities shouldn't use Lombok `@Data` for `equals`/`hashCode`.

### Q2. Does `volatile` make `count++` thread-safe in Java?
- **What the interviewer evaluates:** JMM visibility vs. compound atomicity mastery.
- **Fundamental explanation:** `volatile` guarantees visibility and prevents reordering around that variable via happens-before edges — it provides NO mutual exclusion.
- **Detailed answer:** `count++` compiles into 3 operations (read, add 1, write). Two threads can read the same value simultaneously and overwrite each other (lost update!).
- **Practical example:** Use `AtomicInteger.incrementAndGet()` (CAS loop) or `LongAdder` under high multi-core write contention.
- **Follow-up questions:** When *is* `volatile` sufficient? (Single writer flag / DCL Singleton reference!) What CPU instruction backs `AtomicInteger`?
- **Common answer mistakes:** Assuming `volatile` works like a lightweight `synchronized` lock.
- **SDE-2-level discussion:** Contrast `AtomicLong` CAS spin overhead vs `LongAdder` striped cells under 64-core hot counters, and explain DCL failure without `volatile`.

### Q3. When should you use Virtual Threads (JDK 21) vs. Platform Thread Pools?
- **What the interviewer evaluates:** Modern Java concurrency judgment (not hype!).
- **Fundamental explanation:** Virtual threads are cheap JVM-scheduled M:N threads that unmount from carrier OS threads during blocking I/O.
- **Detailed answer:** Ideal for high-concurrency blocking REST/DB/HTTP services. Useless for CPU-bound math loops (still limited by physical CPU cores!).
- **Practical example:** Spring Boot `spring.threads.virtual.enabled=true` lets clean synchronous `RestClient`/JDBC code scale to thousands of concurrent requests.
- **Follow-up questions:** What causes Virtual Thread pinning in JDK 21? Should you pool Virtual Threads? How do you protect PostgreSQL from 10k concurrent queries?
- **Common answer mistakes:** Saying 'Virtual Threads replace async AND make CPU loops faster' or wrapping them in `Executors.newFixedThreadPool`.
- **SDE-2-level discussion:** Highlight `synchronized` + blocking I/O pinning in JDK 21 (prefer `ReentrantLock`, fixed in JDK 24 JEP 491) and adding a `Semaphore` / HikariCP bulkhead so virtual threads don't overwhelm downstream DBs.

### Q4. Why does a Java container with `-Xmx1g` get OOMKilled (`exit 137`) inside a 1.1 GB Kubernetes pod?
- **What the interviewer evaluates:** Real production JVM memory debugging.
- **Fundamental explanation:** The JVM allocates significant off-heap native memory beyond the Java Heap.
- **Detailed answer:** Total RSS = Heap + Metaspace + Thread Stacks (`threads × -Xss`) + Code Cache + Direct ByteBuffers (Netty/NIO) + GC metadata.
- **Practical example:** Set `-XX:MaxRAMPercentage=70.0` (leaving ~30% headroom for native memory) and monitor container RSS + GC logs.
- **Follow-up questions:** How do you diagnose a Java memory leak vs. native memory leak? Explain G1GC humongous regions.
- **Common answer mistakes:** Assuming `Heap == Container Memory`.
- **SDE-2-level discussion:** Walk through capturing a heap dump (`-XX:+HeapDumpOnOutOfMemoryError` or `jcmd`) into Eclipse MAT Dominator Tree — and remember **never** restart first if capturing forensic state!
