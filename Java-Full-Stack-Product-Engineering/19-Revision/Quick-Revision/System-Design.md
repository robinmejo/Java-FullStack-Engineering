# System Design Quick Revision

## Process

Requirements -> assumptions -> capacity -> API -> data -> architecture -> scaling -> cache -> failures -> security -> bottlenecks.

## Numbers

State average and peak assumptions. Convert monthly traffic to requests per second with rounding and peak factor.

## Storage

Choose SQL for strong relational invariants and flexible queries. Choose Redis for bounded low-latency state. Choose object storage for large files. Choose Kafka for durable event integration.

## Reliability

Use timeouts, retries with jitter, circuit breakers, bulkheads, idempotency, queues, health checks, and observability.

```text
POST /payments
Idempotency-Key: client-generated-unique-key

repeat with same key + same request -> return saved outcome
same key + different request -> reject as conflict
```

The API contract and durable idempotency record matter more than simply retrying a timed-out request.
