# Distributed Data: Eventual Consistency, Saga, Transactional Outbox & CQRS

![Saga Pattern Orchestration and Compensation](../../assets/microservices/saga-choreography-vs-orchestration.svg)

![Transactional Outbox Pattern](../../assets/microservices/transactional-outbox-pattern.svg)

![CQRS Read and Write Model Split](../../assets/microservices/cqrs-read-write-split.svg)

---

## 1. Why Dual Writes Always Break Eventually
```java
// BUG: Not atomic! Crash/timeout between line 1 and line 2 corrupts state silently.
orderRepository.save(order);
kafkaTemplate.send("orders.created", event); // might fail OR succeed before DB rolls back!
```
- **Fix: Transactional Outbox** — insert `order` + `outbox_events` row inside **one local PostgreSQL `@Transactional`**. A separate relay (poller using `FOR UPDATE SKIP LOCKED` or **Debezium CDC**) publishes reliably to Kafka!

## 2. Saga Pattern (Managing Multi-Service Workflows)
- **Choreography:** Services listen and react to each other's events (`OrderCreated → InventoryReserved → PaymentCharged`). Low coupling, easy for 2–3 steps, becomes **spaghetti** at 6+ steps.
- **Orchestration:** One explicit state-machine orchestrator coordinates commands and **compensating transactions** (`releaseStock()`, `refundPayment()`, `cancelOrder()`). Much easier to trace, audit, timeout, and monitor!
- **Remember:** Compensations are **semantic undo** (not magic DB rollbacks) — e.g., sending a *"Cancellation Email"* cannot un-send the earlier email!

## 3. CQRS & Eventual Consistency
- Separate the **write model** (strict ACID PostgreSQL) from **read projections** (Elasticsearch / Redis / denormalized PG table) updated asynchronously via events.
- **UI UX rule:** Account for lag (`"Your order is being processed..."`) — never assume a freshly written record is instantaneously visible in an async search index!
