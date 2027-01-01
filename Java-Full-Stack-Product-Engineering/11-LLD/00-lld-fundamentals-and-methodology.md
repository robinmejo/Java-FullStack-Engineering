# LLD Fundamentals & 60-Minute Interview Method

## The 6-Step Machine-Coding / LLD Rhythm
1. **Clarify Requirements (5 min):** Core flows, actors, scale/concurrency, what is *out of scope*.
2. **Identify Entities & Value Objects (5 min):** Nouns become records/classes; state machines become `enum`s with explicit valid transitions!
3. **Define Responsibilities & Relationships (5 min):** Draw clean ownership (`1:N`, composition vs aggregation); apply SRP & Law of Demeter.
4. **Pick Justified Patterns (5 min):** Strategy for varying policies (pricing, scheduling, matching, splitting), State for lifecycles, Adapter for external SDKs, Factory for creation.
5. **Code Clean Core + Concurrency Guards (30 min):** Thread-safe critical sections (`ReentrantLock`, `ConcurrentHashMap`, `AtomicBoolean`, lock ordering); inject `Clock` for deterministic tests!
6. **Verify & Discuss Trade-Offs (10 min):** Write 3–5 happy + edge + concurrency tests; explain extensions & DB persistence evolution.

> **SDE-2 Rule:** Never cram everything into one `Manager` class — and never create 25 empty interfaces before writing working core logic! Keep every class small, immutable where possible, and testable without Spring.
