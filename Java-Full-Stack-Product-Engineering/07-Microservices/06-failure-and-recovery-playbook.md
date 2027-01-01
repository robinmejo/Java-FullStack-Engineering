# Real Failure Scenarios & Recovery Playbook

| Scenario | What Breaks Without Safeguards | Detection Signal | Resilient Architecture & Recovery |
|---|---|---|---|
| **Payment gateway latency spikes 200ms → 25s** | Tomcat threads & HikariCP pool exhaust; entire Order API goes down (cascading outage!) | Rising p99, pending Hikari threads, `504`s | Strict 2s timeout + Bulkhead + Circuit Breaker `OPEN` + async status polling / `"Processing"` UX |
| **Kafka broker outage right after order DB commit** | Naive `kafka.send()` drops order events silently | Missing downstream shipments / reconciliation gap | **Transactional Outbox** keeps rows safely in PG; relay drains backlog automatically once Kafka recovers! |
| **Duplicate webhook / double-clicked Pay button** | Customer charged twice! | Support tickets / ledger mismatch | `Idempotency-Key` + DB `UNIQUE` constraint returns original result cleanly |
| **Poison-pill malformed Kafka event** | Consumer loops infinitely; partition lag explodes to millions | Consumer lag alert climbing steadily | Bounded retry → **Dead Letter Topic (DLT)** → alert → fix bug → replay DLT safely |
| **Redis cache node restarts cold** | Thundering herd slams PostgreSQL with 100% cache misses | PG CPU 100%, latency spike | Request coalescing (single-flight), rate limit, staggered TTLs, warm critical keys |
| **Partial Saga failure (stock reserved, payment declined)** | Ghost stock locked forever — sells out falsely! | Stuck `PENDING` orders older than SLA | Orchestrator issues compensating `releaseStock()` + scheduled **reaper/reconciliation job** |
