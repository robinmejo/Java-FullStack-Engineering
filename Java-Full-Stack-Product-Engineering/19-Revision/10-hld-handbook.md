# HLD / System Design Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **CAP / PACELC** | Partition → C or A; Else → Latency vs Consistency (banking = CP, feeds = AP). |
| **Scaling ladder** | Query/Index → Pool/Cache → Vertical → Read Replicas → Partition → Shard. |
| **Flash-sale spikes** | CDN + Virtual Waiting Room + Redis TTL hold + PG `UNIQUE` truth. |
| **Instagram celebrity** | Hybrid fan-out (push normal, pull celebrity). |
| **Distributed Rate Limit** | Redis Cluster + atomic **Lua script** (Token Bucket / Sliding Window Counter). |

- **Deep Dive Reference:** [Open Full Domain Guide](../12-HLD-System-Design/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
