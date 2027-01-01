# How to Ask Better Questions: DevOps and Cloud

## Prompt Examples

- **Deployment:** "Given this application and runtime constraints, propose a safe build/deploy/health-check/rollback sequence. Explain assumptions."
- **Container debugging:** "Analyze this sanitized Docker/Kubernetes symptom using logs, events, probes, resource limits, and recent changes. Rank hypotheses."
- **Pipeline review:** "Review this CI/CD pipeline for reproducibility, least privilege, secret exposure, test gates, artifact provenance, and rollback."
- **Performance:** "Help interpret these sanitized metrics and resource limits. Distinguish CPU, memory, I/O, and downstream saturation."
- **Cloud design:** "Compare the relevant AWS services for these workload and recovery requirements, including IAM boundaries and operational tradeoffs."
- **Interview:** "Ask me to diagnose a failed deployment from symptoms in stages; reveal evidence only after I ask for it."

Specify cloud region/service, Kubernetes/runtime version, resource limits, recent deployment, and sanitized logs. Never paste credentials or secret values.
