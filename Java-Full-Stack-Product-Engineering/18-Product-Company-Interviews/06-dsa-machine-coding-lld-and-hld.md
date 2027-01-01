# DSA, Machine Coding, LLD & HLD Interview Strategy

### Q1. How do you stand out in a DSA coding round when you get stuck mid-problem?
- **What the interviewer evaluates:** Structured reasoning under pressure.
- **Fundamental explanation:** Interviewers evaluate *problem-solving process*, not silent perfection.
- **Detailed answer:** Restate constraints → check negatives/duplicates/empty → state brute force + bottleneck → narrate 1–2 candidate data structures → trace examples by hand → write clean code → dry run edge cases.
- **Practical example:** Recognizing 'negative numbers break sliding window' immediately pivots you to Prefix Sum + `HashMap`!
- **Follow-up questions:** How to turn a passing brute force into optimal step-by-step?
- **Common answer mistakes:** Jumping straight into coding silently without clarifying constraints or testing edge cases.
- **SDE-2-level discussion:** Keep calm, ask targeted clarifying questions, and write bug-free readable Java (no clever unreadable one-liners!).

### Q2. What separates a strong SDE-2 LLD / Machine Coding submission from a mediocre one?
- **What the interviewer evaluates:** OO design, extensibility, concurrency & testability.
- **Fundamental explanation:** Clean boundaries, explicit invariants, minimal justified patterns, and working edge/concurrency tests.
- **Detailed answer:** Avoid god classes AND avoid over-engineering 20 empty interfaces. Inject `Clock`, lock per entity/key (not globally), enforce state transitions, and cover 1 race-condition test!
- **Practical example:** See [11-LLD/](../11-LLD/README.md) and [LldCoreSystemsSuite.java](../coding-practice/solutions/machine-coding/LldCoreSystemsSuite.java).
- **Follow-up questions:** How does your in-memory design evolve when running across 5 Kubernetes pods?
- **Common answer mistakes:** Hardcoding pricing/matching `if/else` chains or forgetting concurrency on ticket/spot reservation.
- **SDE-2-level discussion:** Call out exact DB constraints (`UNIQUE(show_id, seat_id)`, atomic conditional `UPDATE`) bridging LLD → production.

### Q3. How do you drive a 45-minute SDE-2 HLD interview without running out of time?
- **What the interviewer evaluates:** Ownership, trade-off clarity & bottleneck focus.
- **Fundamental explanation:** Structure beats drawing 40 random AWS icons!
- **Detailed answer:** 5m FR/NFR → 5m key capacity math → 5m API + DB schema → 15m clean architecture (read + write paths) → 10m deep dive on 2 hardest bottlenecks → 5m security/failures/trade-offs.
- **Practical example:** Saying *'Redis speeds reads, so let's add cache-aside with TTL jitter — and NOT cache balances for debit checks'* scores far higher than buzzwords!
- **Follow-up questions:** How do you adapt the design at 10× traffic or multi-region failover?
- **Common answer mistakes:** Adding Kafka/Cassandra/Kubernetes before clarifying whether you even have 10 RPS or 100k RPS.
- **SDE-2-level discussion:** Explicitly state **revisit triggers** (*'At this scale a single PG primary suffices; at >10k writes/sec I'd shard by tenant_id'*).
