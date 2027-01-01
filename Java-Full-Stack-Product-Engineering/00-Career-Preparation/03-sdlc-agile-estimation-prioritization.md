# SDLC, Agile, Scrum, Estimation & Prioritization

## Learning Objectives
Understand the complete **Software Development Lifecycle (SDLC)**, practical **Agile & Scrum** workflows (beyond ritual checklists), realistic **estimation** techniques, and structured **prioritization** for engineering work.

---

## 1. Software Development Lifecycle (SDLC)

| Phase | Core Activity | Primary Engineering Deliverable | Common Failure If Rushed |
|---|---|---|---|
| **1. Discovery / Requirements** | Clarify business problem, FRs, NFRs, constraints | Problem statement + acceptance criteria | Building the wrong feature flawlessly |
| **2. Design & Architecture** | Data model, API contract, failure modes, security, migration plan | Mini-RFC / ADR + schema/API draft | Costly rewrites mid-sprint or outages later |
| **3. Implementation** | Modular, clean, incremental PRs behind flags if risky | Reviewed, readable code + config | Unreviewable 2,000-line "big bang" PRs |
| **4. Testing & Verification** | Unit, integration, contract, E2E, perf, security checks | Automated green suite + edge-case proof | Manual regressions on every release |
| **5. Release & Deployment** | CI/CD, blue-green/canary, DB migrations, feature flags | Safe rollout + verified rollback procedure | Broken production migrations & downtime |
| **6. Operate & Observe** | Metrics, logs, traces, alerts, SLO tracking | Dashboards, runbooks, on-call readiness | Discovering outages from angry customers |
| **7. Learn & Iterate** | Retrospectives, RCAs, usage analytics, tech debt payback | Improved backlog & fewer repeat bugs | Accumulating fragile legacy systems |

**Production consideration:** **Database migrations** must usually follow **Expand-and-Contract** so old and new application versions can run concurrently during rolling deployments:
1. *Expand:* Add nullable new column / new table.
2. *Dual-write / backfill:* Deploy code writing to both; backfill old rows.
3. *Switch reads:* Verify consistency; read from new column.
4. *Contract:* Remove old column in a *later* release.

---

## 2. Agile & Scrum in High-Performing Product Teams

**Concept:** Agile is about **short feedback loops and adapting safely to reality**, not memorizing ceremony names.

| Ceremony | Healthy Purpose | Anti-Pattern to Avoid |
|---|---|---|
| **Backlog Refinement** | Break epics into small vertical slices; surface dependencies & unknowns early | Estimating vague 1-sentence tickets inside sprint planning |
| **Sprint Planning** | Commit to a realistic **sprint goal** based on capacity (accounting for bugs, reviews, on-call) | Filling 100% of hours with tickets leaving zero buffer for reviews/incidents |
| **Daily Standup** | Sync on progress toward the sprint goal and **unblock immediately** | Reciting Jira status updates to a manager |
| **Sprint Review / Demo** | Gather real stakeholder feedback on working software | Slide decks without live behavior |
| **Retrospective** | Identify 1–2 concrete process/engineering experiments with owners | Venting with zero action items tracked |

> **Remember:** Vertical slicing (*thin working Angular → Spring Boot → PostgreSQL slice*) beats horizontal slicing (*"Sprint 1: all DB tables; Sprint 2: all APIs; Sprint 3: all UI"*) because integration surprises surface on Day 2 instead of Day 28.

---

## 3. Estimation (Why Estimates Fail & How to Improve)

Estimates are **probabilistic ranges**, never promises. Good estimators explicitly separate:
- **Known work** (coding, DTOs, UI binding)
- **Often-forgotten work** (DB migration safety, authZ checks, unit/integration tests, PR rework, observability, docs, QA buffer, rollout verification)
- **Unknowns / risk** (unfamiliar legacy service, external API quirk) → time-box a **spike** (e.g., 4–8 hours) before committing.

**Practical technique — Break Down + Range:**
Instead of saying *"That's 5 points"*, break it down:
- Schema + migration + backfill script: ~0.5d
- Service + `@Transactional` + idempotency + unit tests: ~1d
- Controller + OpenAPI + RBAC + Testcontainers integration tests: ~1d
- Angular form + service + error states + spec: ~1.5d
- PR review, staging verification, dashboards, rollout buffer: ~1d
- **Communicated estimate:** *"Roughly 4–6 engineering days, assuming the external payroll webhook contract is already finalized."*

**Common mistake:** Never multiply optimistic coding hours by 1 and promise a date. Account for reviews, context switching, meetings, and edge cases honestly.

---

## 4. Prioritization Frameworks

| Framework | Best For | How It Works |
|---|---|---|
| **Impact × Effort (2×2)** | Quick backlog triage | Do High-Impact / Low-Effort first; slice or defer High-Effort / Low-Impact |
| **MoSCoW** | Release scoping | **M**ust have, **S**hould have, **C**ould have, **W**on't have (this release) |
| **RICE** | Product feature ranking | `(Reach × Impact × Confidence) / Effort` |
| **Risk-First** | Technical migrations & debt | Tackle highest blast-radius / irreversible risk early via small reversible steps |

**Engineering rule for tech debt prioritization:** Tie every tech-debt proposal to a **business or delivery cost** (*"Without fixing N+1 and missing indexes, every payroll cycle risks 504 timeouts and blocks onboarding our next enterprise client"*), never *"the code looks ugly"*.
