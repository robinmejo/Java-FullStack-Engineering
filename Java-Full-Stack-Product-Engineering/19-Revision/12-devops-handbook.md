# DevOps & Cloud Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Dockerfile** | Multi-stage, JRE 21 Alpine, non-root `USER`, `MaxRAMPercentage=70.0`, dep layer cached first. |
| **K8s probes** | Liveness = JVM alive (no DB check!); Readiness = dependencies ready. |
| **Migrations** | Expand-and-Contract for zero-downtime rolling deploys. |
| **AWS VPC** | ALB in public subnet; ECS/EKS in private app subnet; RDS Multi-AZ in isolated private subnet. |

- **Deep Dive Reference:** [Open Full Domain Guide](../14-DevOps-Cloud/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
