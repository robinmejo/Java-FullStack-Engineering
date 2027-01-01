# HLD 16 — Logging, Metrics & Monitoring Platform

## 1. Architecture Diagram
![Logging, Metrics & Monitoring Platform Architecture](../assets/system-design/hld-16-logging-monitoring.svg)

## 2. Functional Requirements
- Ingest logs, metrics, and distributed traces from thousands of pods; search logs by `traceId`/service/level; dashboard charts; SLO burn alerts.

## 3. Non-Functional Requirements
- Ingestion must never crash/slow production apps; high write volume; hot/warm/cold retention tiers for cost control!

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Illustrative: 1,000 pods × 200 log lines/s ≈ 200k lines/s (~100 MB/s raw → compressed ~10–20× in cold S3!).

## 5. API Design
- OTel OTLP/gRPC ingest · `GET /api/v1/logs?traceId=...&from=...&to=...` · PromQL metric queries.

## 6. Data Modeling & Database Selection
- Time-partitioned log chunks (OpenSearch/Loki) + Time-Series DB labels (`service`, `env`, `status_class` — **low cardinality only!**).

**Database choice:** **TSDB (Prometheus/Mimir/VictoriaMetrics)** for metrics + **Loki/OpenSearch** for logs + **Tempo/Jaeger** for traces + **S3** cold archive.

## 7. Components & Responsibilities
- Pod OTel Agents (non-blocking ring buffer + batching), OTel Collectors (PII scrub, sampling!), Kafka buffer, Storage Writers, Grafana + Alertmanager.

## 8. Data Flow (Read & Write Paths)
- App writes structured JSON/OTLP → local agent batches → Collector scrubs PII & tail-samples traces → Kafka absorbs outage spikes → writes TSDB/Log store → Alertmanager evaluates SLO rules.

## 9. Synchronous vs. Asynchronous Communication
- Completely async & loss-tolerant (drop debug logs before stalling checkout pods!).

## 10. Caching Strategy
- Query cache for repeated dashboard time ranges; roll up raw 10s metrics into 5m/1h downsamples for long-range charts!

## 11. Scaling Strategy
- Horizontally scale collectors & ingestors via Kafka partitions; enforce **per-team ingestion quotas**!

## 12. Security Boundaries
- Scrub passwords/JWTs/emails/cards inside Collector **before** indexing; RBAC per team/service logs; immutable audit retention.

## 13. Failure Scenarios & Recovery
- Observability system itself down during outage → **independent external synthetic ping/alerting** + local disk spooling on agents!

## 14. Bottlenecks
- **High-cardinality metric explosion** (putting `userId`/`orderId` as Prometheus label OOMs TSDB!).

## 15. Trade-Offs
- 100% full-text indexing (fast search, huge cost) vs. Loki label-index + compressed S3 chunks (cheaper, slower ad-hoc grep).

## 16. Interview Follow-Up Questions
- Tail-based trace sampling (keep 100% of errors & slow traces, 1% of healthy!), alert fatigue reduction via SLO burn rates.
