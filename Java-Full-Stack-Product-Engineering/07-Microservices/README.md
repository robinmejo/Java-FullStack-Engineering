# Microservices and Distributed Systems

## Learning Objectives

- Choose boundaries and communication styles.
- Handle partial failure, consistency, retries, and duplicate delivery.
- Operate Kafka, Redis, gateways, tracing, and resilience patterns.

## Decomposition

Start with a modular monolith unless independent deployment or scaling is a proven need. Split around stable business boundaries, data ownership, and operational failure domains.

## Communication

| Style | Use |
|---|---|
| REST | Request-response CRUD and public APIs |
| gRPC | Efficient typed internal service calls |
| Kafka/events | Durable asynchronous integration |

No communication is failure-free. Every remote call needs timeout, retry policy, circuit behavior, and observability.

## Kafka Concepts

A topic is partitioned. A partition is ordered for that partition. A consumer group distributes partitions among consumers. Offsets represent progress, not permanent data loss.

```java
kafkaTemplate.send(
    "order-events",
    order.id().toString(),
    new OrderCreated(order.id(), order.customerId()));
```

The order ID is the message key, so events for one order are routed to the same partition and can preserve per-order order. It does not provide global ordering. The producer must inspect send failures; durable publishing generally requires an outbox because a database commit and broker publish are not one atomic operation by default.

## Idempotency

Store a unique request key and operation result at the processing boundary:

```text
payment request P1 -> key payment:P1
first processing: execute payment and save result
repeat processing: return saved result, do not charge again
```

The database operation and idempotency record must be coordinated through a transaction or a durable outbox/state machine.

## Redis Cache-Aside Example

```java
ProductView findProduct(String tenantId, String productId) {
    String key = "product:" + tenantId + ":" + productId;
    ProductView cached = redisTemplate.opsForValue().get(key);
    if (cached != null) return cached;

    ProductView loaded = repository.findView(tenantId, productId)
        .orElseThrow(ProductNotFoundException::new);
    redisTemplate.opsForValue().set(key, loaded, Duration.ofMinutes(5));
    return loaded;
}
```

Cache-aside checks Redis, loads the source of truth on a miss, and sets a bounded TTL. Tenant is part of the key to prevent cross-tenant cache collisions. Writes need a deliberate invalidation/update policy; a cache miss or Redis outage must not become a false success.

## Saga

A saga coordinates local transactions and compensation. Prefer explicit states and timeouts. A compensation is a domain action, not a guarantee that every side effect can be undone without another step.

## Resilience

- Timeouts prevent indefinite waits.
- Retries require bounded attempts and backoff.
- Jitter avoids synchronized retries.
- Circuit breakers stop calls to unhealthy dependencies.
- Bulkheads isolate failure capacity.
- Rate limiters protect resources.

## Exercises

1. Design an order, inventory, payment saga.
2. Implement a Kafka consumer that handles duplicate events.
3. Add retry, timeout, and circuit-breaker configuration.
4. Trace one request across services.
