# Microservices & Distributed Systems Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Start simple** | Modular monolith first; extract services for scale, team autonomy, or fault isolation. |
| **Dual-write fix** | **Transactional Outbox** (`orders` + `outbox_events` in 1 local PG tx) + relay/CDC. |
| **Kafka guarantees** | Ordered per **partition** only; at-least-once ⇒ idempotent consumer (`processed_events` PK) + DLT. |
| **Resilience order** | Timeout → Bounded Retry + Backoff + Jitter (idempotent!) → Circuit Breaker → Bulkhead → Rate Limit. |
| **Observability** | Metrics (when) + Traces `traceparent` (which hop) + Structured JSON logs (why). |

- **Deep Dive Reference:** [Open Full Domain Guide](../07-Microservices/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
