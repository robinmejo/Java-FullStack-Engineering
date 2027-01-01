# Microservices, Kafka & Redis Interviews

### Q1. How do you prevent losing or duplicating events when saving to PostgreSQL and publishing to Kafka?
- **What the interviewer evaluates:** Mastery of the dual-write problem.
- **Fundamental explanation:** PostgreSQL and Kafka cannot participate in a single native atomic commit.
- **Detailed answer:** Use the **Transactional Outbox** pattern: write domain row + `outbox_events` row in **one local PG `@Transactional`**. A relay (`SKIP LOCKED` poller or Debezium CDC) publishes to Kafka at-least-once. Consumers deduplicate via `processed_events(event_id PK)` inside their own DB tx!
- **Practical example:** Order creation guarantees the `OrderCreated` event publishes even if Kafka goes down for 20 minutes!
- **Follow-up questions:** Why isn't `@TransactionalEventListener(AFTER_COMMIT)` alone safe enough? What happens to poison-pill events?
- **Common answer mistakes:** Writing `repo.save(order); kafka.send(event);` inside `@Transactional`.
- **SDE-2-level discussion:** Compare poller latency/load vs Debezium CDC ops complexity, and design Dead Letter Topic (DLT) retry + replay runbooks.

### Q2. Explain Kafka ordering guarantees, consumer rebalancing, and what happens if you have 6 consumers for 3 partitions.
- **What the interviewer evaluates:** Real Kafka operational understanding.
- **Fundamental explanation:** Kafka orders messages strictly within **one partition**, never globally across a topic.
- **Detailed answer:** Inside one consumer group, each partition assigns to **at most 1 consumer** → 3 consumers work, **3 sit completely idle**! Key messages by `orderId` for per-order ordering.
- **Practical example:** Scaling throughput requires increasing partitions (careful: changing partition count breaks key hashing for future messages!).
- **Follow-up questions:** How to avoid duplicate processing during consumer rebalance? Cooperative sticky assignor? `acks=all` + `min.insync.replicas=2`?
- **Common answer mistakes:** Claiming Kafka gives global FIFO ordering across all partitions.
- **SDE-2-level discussion:** Discuss offset commit *after* durable DB processing, hot-key partition skew, and separate priority topics (`otp` vs `promo`) for bulkhead isolation.

### Q3. How do you prevent Redis cache stampede, penetration, and avalanche?
- **What the interviewer evaluates:** Production caching maturity.
- **Fundamental explanation:** Naive cache-aside turns Redis misses/expirations into sudden DB-killing floods.
- **Detailed answer:** Stampede (hot key expires → single-flight lock / early refresh); Penetration (missing IDs → negative short-TTL cache or Bloom filter); Avalanche (synchronized expiry → TTL jitter!).
- **Practical example:** Never cache mutable bank balances for debit checks — reserve Redis for read-heavy catalog, sessions, rate limits, and timelines!
- **Follow-up questions:** Why isn't Redis `SET NX` alone a 100% safe lock for money transfers?
- **Common answer mistakes:** Assuming Redis is persistent like PostgreSQL by default.
- **SDE-2-level discussion:** Explain Redis failover + GC pause breaking naive distributed locks without DB fencing tokens / unique constraints.
