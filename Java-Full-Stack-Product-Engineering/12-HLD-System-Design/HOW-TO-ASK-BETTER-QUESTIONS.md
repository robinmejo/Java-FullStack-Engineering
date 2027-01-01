# How to Ask Better Questions: High-Level Design

## Prompt Examples

- **Interview practice:** "Give me a system-design prompt only. Let me clarify requirements and estimate capacity before offering feedback."
- **Architecture review:** "Review this design against stated availability, latency, throughput, consistency, and cost goals. Find bottlenecks and single points of failure."
- **Capacity estimate:** "Check my traffic/storage estimate step by step. State units, peak factor, assumptions, and uncertainty; do not invent benchmark numbers."
- **Database choice:** "Compare SQL, document store, cache, and event log for these access patterns, invariants, scale, and recovery requirements."
- **Failure scenario:** "Walk through a region/dependency/broker outage. Show user impact, data risk, recovery, and operational signals."
- **Interview follow-ups:** "After my design, ask about partitioning, hot keys, cache invalidation, idempotency, and failure handling one at a time."

Provide workload assumptions, geographic scope, SLAs, data-retention needs, and consistency expectations.
