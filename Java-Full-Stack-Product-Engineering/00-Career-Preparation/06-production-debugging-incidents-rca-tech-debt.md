# Production Debugging, Incidents, RCA, Tech Debt & Reliability

## Learning Objectives
Handle live production failures calmly, run blameless **Root Cause Analyses (RCAs)**, manage **technical debt** pragmatically, and design systems with **maintainability, reliability, and performance** built in.

---

## 1. Calm Production Debugging Protocol

When production breaks, **restore service first; investigate deep causes second** — never start refactoring live during an outage.

1. **Triage & Confirm Impact:** What is broken, for whom, since when, and what is the blast radius (5% of traffic vs. all checkouts)?
2. **Correlate Changes:** Recent deploy, config/secret change, DB migration, traffic spike, expired cert, downstream outage?
3. **Mitigate Fast (Stop the Bleeding):** Roll back deploy, toggle feature flag off, scale pods, shed non-critical traffic, fail over.
4. **Collect Evidence (Before Restarting if Possible!):** Preserve logs, correlation IDs, thread dump (`jstack`), heap summary/dump (on OOM), active DB queries (`pg_stat_activity`), CPU/memory/GC graphs.
5. **Form & Test Hypotheses:** Change one variable at a time; prove causality with data, not gut feel.
6. **Verify Recovery:** Check error rate, p95/p99 latency, queue lag, and synthetic smoke checks — not just "pod is green."

> **Common mistake:** Blindly restarting a leaking or deadlocked JVM pod without capturing a thread/heap dump destroys the forensic evidence you needed to prevent the next outage.

---

## 2. Incident Management Roles & Communication

| Role | Responsibility |
|---|---|
| **Incident Commander (IC)** | Coordinates responders, tracks timeline, protects focus — usually does *not* type fixes themselves |
| **Operations / Technical Lead** | Investigates metrics/logs and executes mitigation safely |
| **Communications Lead** | Sends concise, factual status updates to stakeholders/customers at regular intervals (e.g., every 15–30 min) |

**Good status update format:**
`[SEV-2 | Investigating | 14:20 UTC] Checkout returning HTTP 504 for ~18% of requests since 14:07 UTC following release v2.14.1. Rolling back to v2.14.0 now. Next update at 14:35 UTC.`

---

## 3. Blameless Root Cause Analysis (RCA)

**Concept:** Humans make mistakes inside systems that allowed them to happen. A blameless RCA fixes **systemic guardrails** (tests, alerts, timeouts, limits, automation), never punishes an individual.

### Minimal RCA Structure
1. **Summary & Impact:** Duration, affected users/SLOs, revenue/data impact.
2. **Timeline (UTC):** Detection → triage → mitigation → resolution (include gaps in detection!).
3. **Root Cause (5 Whys):** Chain from symptom to underlying systemic gap.
   - *Why 504s?* Thread pool exhausted.
   - *Why exhausted?* DB connections maxed out.
   - *Why maxed out?* Payment HTTP call ran inside `@Transactional`.
   - *Why did it hang?* No client read timeout configured.
   - *Why wasn't that caught?* Shared HTTP client config had no guardrail test or linter rule.
4. **What Went Well / What Went Poorly / Where We Got Lucky.**
5. **Action Items (Owner + Due Date + Type):** Prevent, Detect Faster, Mitigate Safer.

---

## 4. Technical Debt, Maintainability, Reliability & Performance

| Concept | Engineering Reality | Practical Habit |
|---|---|---|
| **Technical Debt** | Deliberate shortcuts *can* be smart when tracked & paid back; accidental mess compounds interest every sprint | Tag temporary shortcuts with `TODO(debt): reason + exit trigger`; reserve steady capacity (~15–20%) for reliability & debt |
| **Maintainability** | Code is read ~10x more than written; optimize for the next engineer debugging at 2 AM | Small cohesive methods, clear names, shallow nesting, tests that document invariants |
| **Reliability** | Systems *will* fail; design to contain blast radius & recover cleanly | Timeouts everywhere, bounded retries + backoff + jitter, idempotency, circuit breakers, graceful degradation |
| **Performance** | **Measure before optimizing.** Premature micro-optimization adds complexity for zero gain | Track SLI/SLOs (p50/p95/p99, error rate, saturation); fix algorithmic & DB bottlenecks before tweaking JVM flags |

> **Remember:** Define **SLI** (measured signal, e.g., successful checkout rate), **SLO** (target, e.g., 99.9% over 30 days), and **Error Budget** (0.1% allowable failure window). When the error budget burns fast, pause risky features and invest in reliability.
