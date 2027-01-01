# Performance, Load, Stress, Security Testing & SonarQube

- **Load test (k6):** Validate p95/p99 latency and error rate at **expected peak RPS + 2× headroom**; run against isolated staging matching prod DB row counts (testing on 50 rows hides every missing index!).
- **Stress / Spike test:** Ramp past capacity to verify graceful degradation (`429`/`503`, circuit breaker opens, **zero data corruption!**) and clean recovery afterward.
- **Static Analysis & SonarQube:** Enforce **Clean as You Code** quality gates on new PR code (bugs, vulnerabilities, security hotspots, code smells, cognitive complexity, duplicated blocks) — **do not suppress rules blindly without justification!**
- **Java extras:** Checkstyle/Spotless (formatting), SpotBugs/ErrorProne (null/concurrency bugs), Trivy/OWASP Dependency-Check/Dependabot (known CVEs).
