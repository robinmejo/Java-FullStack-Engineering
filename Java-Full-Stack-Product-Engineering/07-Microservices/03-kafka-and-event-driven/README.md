# Apache Kafka, Event-Driven Architecture, Offsets & Idempotency

![Apache Kafka Topics, Partitions and Consumer Groups](../../assets/microservices/kafka-topics-partitions-groups.svg)

---

## 1. Core Kafka Mechanics (KRaft Mode — ZooKeeper Removed!)
- **Topic:** Named append-only log stream (`orders.events`).
- **Partition:** Ordered, immutable shard of a topic. **Ordering is guaranteed ONLY within a single partition!** Pick `key = orderId` (or `accountId`) so all events for one entity land in the same partition.
- **Consumer Group:** Enables horizontal scaling — each partition is consumed by **at most 1 consumer instance** inside a group (so max parallelism in a group = partition count!).
- **Offset:** Monotonic integer position per partition. Commit offsets **after** durable processing (disable `enable.auto.commit` for critical workflows to prevent silent message loss on crash!).

## 2. Delivery Semantics & Why Idempotency Is Mandatory
- **At-most-once:** Commit offset *before* processing → fast, may **lose** messages.
- **At-least-once (Production default):** Process + commit DB state, *then* commit offset → crash between them causes **redelivery (duplicates!)**.
- **Idempotent Consumer Pattern:**
  Store `event_id` in a `processed_events(event_id PRIMARY KEY, processed_at)` table **inside the exact same PostgreSQL transaction** as the business update! Duplicate redelivery hits PK conflict → skip safely & ack offset!
- **Poison pill messages:** Never retry an unparseable message forever blocking the whole partition! Route after `N` retries to a **Dead Letter Topic (DLT / DLQ)** with alert & replay runbook.
- **Producer safety:** `acks=all` + `enable.idempotence=true` + `min.insync.replicas=2` prevents lost/duplicated broker writes during leader failover.
