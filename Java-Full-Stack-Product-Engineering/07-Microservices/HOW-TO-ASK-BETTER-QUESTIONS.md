# How to Ask Better Questions: Microservices

## Prompt Examples

- **Architecture:** "Given service boundaries, traffic, and consistency requirements, compare modular monolith, synchronous services, and event-driven options. Explain operational costs."
- **Kafka internals:** "Trace this event from producer through topic partition, consumer group, offset commit, retry, and failure. Explain ordering and duplicate-delivery assumptions."
- **Failure analysis:** "For this sanitized timeline, distinguish timeout, retry, duplicate delivery, and partial completion. Design an idempotent recovery path."
- **Design review:** "Review this saga/outbox design for atomicity gaps, replay safety, poison messages, ordering, and observability."
- **Implementation exercise:** "Give me requirements and hints to implement a retry-safe consumer; keep the solution separate until I submit an attempt."
- **Interview:** "Ask me to design an order workflow and progressively probe consistency, service ownership, retries, and compensation."

State broker version, delivery semantics, key/partition strategy, database ownership, timeout budgets, and which effects cannot be undone.
