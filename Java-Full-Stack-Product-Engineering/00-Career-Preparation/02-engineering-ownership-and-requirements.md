# Engineering Ownership & Requirements Analysis

## Learning Objectives
Master the mindset shift from **ticket implementer** to **end-to-end feature owner**, and learn how to extract, structure, and challenge both **functional** and **non-functional** requirements before writing a single line of code.

---

## 1. Ticket Implementer vs. End-to-End Owner

**Concept:** Engineering ownership means treating a feature as **your responsibility from idea until it runs reliably in production** — not just until your PR merges.

| Lifecycle Stage | Ticket Implementer | End-to-End Engineer (Owner) |
|---|---|---|
| **Requirement intake** | Starts coding from a 2-line Jira ticket | Clarifies edge cases, roles, failure behavior, duplicate requests, & non-goals |
| **Design** | Copies pattern from nearest existing controller | Checks DB schema, indexes, API contract, backward compatibility, security, & rollback plan |
| **Implementation** | Implements happy path only | Handles validation, timeouts, idempotency, structured errors, & clean abstractions |
| **Testing** | Tests manually via Postman once | Writes unit + integration + negative-case tests (and updates contract/UI tests) |
| **Code review** | Defends code defensively; wants fast LGTM | Explains context in PR description; welcomes feedback; flags follow-up tech debt |
| **Deployment** | Tosses build over the fence to QA/DevOps | Watches rollout metrics/logs, verifies feature flag/migration safety, knows rollback trigger |
| **Post-launch** | Moves immediately to next ticket | Confirms SLOs, removes dead flags, documents runbook, shares lessons in RCA if anything breaks |

**Practical example (Employee Transfer Endpoint):**
A ticket says: *"Add API to transfer an employee to another department."*
- **Implementer:** Writes `PUT /employees/{id}/department` updating `department_id`.
- **Owner asks before coding:**
  1. Who is allowed to trigger this (`HR_ADMIN` only, or managers of *both* departments)?
  2. Does the target department need to exist and be `ACTIVE`? What if it's archived?
  3. What if two HR admins transfer the same employee simultaneously (optimistic lock `@Version`)?
  4. Must transfer history be preserved in an audit table for payroll/compliance?
  5. Do downstream services (payroll, access control, email) need an event (transactional outbox)?
  6. What should happen if the UI retries after a timeout (idempotency)?
  7. Does Angular show stale cached permissions/department data afterward?

---

## 2. Functional Requirements (FR)

**Concept:** Functional requirements describe **what** the system must do — observable behaviors, business rules, inputs, outputs, and state transitions.

How to capture FRs cleanly:
- **Actors & Permissions:** Who initiates each action? What resources can they view/modify?
- **Core Flows (Happy Path):** Exact inputs, validations, calculations, outputs, and side effects.
- **State Machine / Lifecycle:** Allowed states and illegal transitions (e.g., `DRAFT → SUBMITTED → APPROVED`, never `APPROVED → DRAFT`).
- **Edge & Error Cases:** Empty/null input, missing IDs, duplicates, boundary dates/amounts, partial failures.
- **Out of Scope (Non-Goals):** Explicitly state what you are *not* building in this iteration to prevent scope creep.

---

## 3. Non-Functional Requirements (NFR)

**Concept:** Non-functional requirements describe **how well** the system must behave under real traffic, failure, growth, and attack.

| NFR Category | Concrete Questions to Ask | Example Target (Template) |
|---|---|---|
| **Performance / Latency** | Expected p50, p95, p99 response times? | Search p95 < 250 ms at 100 RPS |
| **Throughput & Scale** | Current + 12-month peak RPS, users, row count? | 5M employee records, 500 concurrent users |
| **Availability & Reliability** | Acceptable downtime? Graceful degradation? | 99.9% monthly uptime (~43.8 min/mo budget) |
| **Consistency** | Strong (money/inventory) or eventual (analytics)? | Strong ACID for transfers; eventual for search index |
| **Security & Privacy** | AuthN/Z, PII encryption, masking, audit trail? | RBAC + tenant check + no PII in logs |
| **Observability** | Logs, metrics, traces, alert thresholds? | Correlation ID, p95 latency + 5xx rate alerts |
| **Maintainability** | Extensibility, backward-compatible API/DB migrations? | Expand-and-contract schema migrations |
| **Cost & Compliance** | Data retention, region residency, GDPR/SOC2? | 7-year immutable audit retention |

> **Remember:** *"Should be fast and scalable"* is **not** a requirement. Always turn vague adjectives into measurable numbers or explicit trade-offs.

---

## 4. One-Page Feature Clarification Template

```markdown
# Feature: <Name>
- **Problem & Goal:** <Why we are building this; success metric>
- **Actors & Roles:** <Who can call what>
- **Functional Requirements:** <Bullet list + state transitions>
- **Edge Cases & Errors:** <404, 409 conflict, duplicates, external timeout>
- **Non-Functional Requirements:** <RPS, p95, consistency, retention, security>
- **Non-Goals (Out of Scope):** <Explicit exclusions>
- **Open Questions:** <Owner + deadline for each>
```

See also: [how-to-clarify-requirements.md](../question-skills/how-to-clarify-requirements.md) for DSA, Backend, and Database checklists.
