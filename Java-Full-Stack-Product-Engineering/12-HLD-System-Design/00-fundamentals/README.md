# HLD Fundamentals & 45-Minute Interview Framework

![CAP and PACELC Theorems](../../assets/system-design/hld-cap-pacelc.svg)

## Core Concepts Reference
| Concept | Key Engineering Reality |
|---|---|
| **Scalability vs. Performance** | Performance = fast for 1 user; Scalability = stays fast as load/data grows 100× |
| **Availability vs. Reliability** | 99.9% = ~43.8 min/mo downtime; 99.99% = ~4.38 min/mo; Reliability = performs *correctly* without losing data |
| **Latency vs. Throughput** | Track **p50 / p95 / p99** tail latency (never only averages!) alongside RPS |
| **Vertical vs. Horizontal Scaling** | Vertical hits hardware ceiling & SPOF; Horizontal requires stateless pods + distributed state |
| **Load Balancing (L4 vs L7)** | L4 (TCP fast) vs L7 (HTTP path/header routing, TLS termination); health checks eject bad pods |
| **Caching & CDN** | CDN pushes static/media bytes to edge ISPs; Redis cuts DB read latency (handle stampede/penetration/avalanche!) |
| **Replication / Partitioning / Sharding** | Replication scales reads & HA; Partitioning slices 1 DB; Sharding splits writes across N nodes |
| **Queues vs. Event Streaming** | Queues (SQS/RabbitMQ) delete on ack for work items; Streams (Kafka) retain ordered log for replay & fan-out |
| **Backpressure** | Bounded queues + `429`/`503` + consumer pause protect memory from slow downstream cascades |
| **Serverless Trade-Offs** | Great for spiky event jobs & zero ops; watch cold starts, execution limits, and VPC/DB connection spikes |

## 45-Minute SDE-2 System Design Pace
1. **0–5m:** Clarify FRs, NFRs (read/write ratio, consistency, latency), & explicit non-goals.
2. **5–10m:** Quick order-of-magnitude capacity math (only numbers that change the design!).
3. **10–15m:** Core API contracts + DB choice + minimal schema.
4. **15–30m:** Draw clean end-to-end architecture (read path + write path).
5. **30–40m:** Deep dive on the 2 hardest bottlenecks (hot keys, concurrency, failover, caching).
6. **40–45m:** Security, observability, trade-offs, and *"What would you change at 10× scale?"*
