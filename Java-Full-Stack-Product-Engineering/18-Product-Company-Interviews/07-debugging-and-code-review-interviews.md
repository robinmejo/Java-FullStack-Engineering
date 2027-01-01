# Debugging & Code Review Interviews

### Q1. Walk me through debugging a Spring Boot API whose p95 jumped from 120ms to 6 seconds after a release.
- **What the interviewer evaluates:** Real production triage discipline.
- **Fundamental explanation:** Hypothesis-driven narrowing beats random restarts or guessing.
- **Detailed answer:** 1) Check blast radius & recent deploy/migration diff. 2) Check Metrics/Traces (which span slowed: app CPU, GC pause, HikariCP pending, or SQL?). 3) Inspect `pg_stat_activity` + `EXPLAIN` or thread dump (`jcmd Thread.print`). 4) Mitigate fast (rollback/flag), then prove root cause & add regression alert/test!
- **Practical example:** Often it's a missing index on a new filter, an N+1 introduced in a mapper, or an HTTP client lacking a timeout inside `@Transactional`.
- **Follow-up questions:** What forensic data must you capture *before* restarting a pod?
- **Common answer mistakes:** Immediately saying 'restart the server' or 'double the pod replicas/Hikari pool.'
- **SDE-2-level discussion:** Distinguish symptom mitigation from systemic prevention in a blameless RCA.

### Q2. How do you approach a live Code Review interview round?
- **What the interviewer evaluates:** Prioritizing real risk over formatting nitpicks.
- **Fundamental explanation:** Start with highest blast-radius risks first: **Correctness → Security/IDOR → Data/Tx/Concurrency → Reliability/Timeouts → Tests → Readability**.
- **Detailed answer:** State *exact risk*, *concrete scenario breaking it*, and *minimal fix* — label optional polish as `nit:`.
- **Practical example:** Practice on [DBG-01 Five Production Bugs](../coding-practice/debugging/01-five-production-bugs.md) and [how-to-review-code.md](../question-skills/how-to-review-code.md).
- **Follow-up questions:** How do you handle an author who pushes back on a blocking security concern?
- **Common answer mistakes:** Listing 10 variable-renaming nits while missing an SQL injection or double-debit race condition!
- **SDE-2-level discussion:** Frame feedback around concrete user/business risk and shared standards, never ego.
