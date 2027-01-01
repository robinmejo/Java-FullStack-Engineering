# Microservices Order Management System

## Services

- API Gateway
- User
- Product
- Order
- Inventory
- Payment
- Notification

## Infrastructure

Use Kafka for domain events, Redis for appropriate short-lived state or caching, PostgreSQL for service-owned data, and distributed tracing.

## Order Flow

```text
create order -> reserve inventory -> authorize payment
-> confirm order -> publish notification
```

Every transition should have an explicit state and timeout. Compensation or retry behavior must be stated before implementation.

## Technical Slice: Transactional Outbox

```java
@Transactional
public OrderId createOrder(CreateOrder command) {
    Order order = orderRepository.save(Order.pending(command));
    outboxRepository.save(OutboxEvent.orderCreated(order));
    return order.id();
}
```

The business row and event row are committed in the same database transaction. A separate relay publishes unsent outbox rows to Kafka and records delivery progress. The relay may publish an event more than once after a crash, so consumers remain idempotent; this pattern does not create end-to-end exactly-once side effects.

## Reliability Requirements

- Service data ownership
- Idempotent consumers
- Bounded retries and backoff
- Circuit breakers
- Dead-letter or replay strategy
- Correlation and trace IDs
