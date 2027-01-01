# Technical Decision-Making, Design Discussions & Collaboration

## Learning Objectives
Learn to make defensible, reversible **technical decisions**, document them with **Architecture Decision Records (ADRs)**, lead productive **design discussions**, and collaborate effectively across backend, frontend, QA, DevOps, and product teams.

---

## 1. One-Way vs. Two-Way Door Decisions

**Concept:** Match decision rigor to **reversibility** and **blast radius**:
- **Two-way doors (reversible, low cost):** DTO naming, internal helper class layout, choosing a chart component. Decide fast, iterate if needed.
- **One-way doors (hard/expensive to reverse):** Public API contracts, database engine choice, multi-tenancy isolation model, distributed transaction architecture, payment ledger schema. Gather data, write a short ADR, and invite challenge.

---

## 2. How to Make & Document Decisions (ADR Template)

Never jump straight to a favorite tool (*"Let's use Kafka!"*). Always compare **at least two realistic options** — including the **boring/simple baseline**:

```markdown
# ADR-0004: Order-to-Notification Event Delivery
- **Status:** Proposed | Accepted | Superseded
- **Date:** YYYY-MM-DD
- **Context:** Order confirmation emails/SMS currently run synchronously inside
  `POST /orders`, causing timeouts when the email provider degrades and losing
  notifications on transient 5xx responses.
- **Constraints:** No lost confirmations; order checkout p95 < 300ms; team already
  runs PostgreSQL 16 and Spring Boot 3.4; small team (5 engineers).
- **Options Considered:**
  1. *Sync HTTP + retry:* Simple, but couples checkout uptime to email provider latency.
  2. *Transactional Outbox + DB poller (scheduled worker):* Atomic with order commit,
     zero new infra, handles ~100s events/sec easily.
  3. *Transactional Outbox + Debezium + Kafka:* Scales to very high throughput and
     multiple consumers, but adds operational complexity.
- **Decision:** Start with **Option 2 (Outbox + poller)** with a clean publisher interface
  so we can swap to Kafka when throughput or multi-team fan-out justifies it.
- **Consequences:**
  - (+) Checkout decoupled from provider outages; zero new infra to operate.
  - (-) Slight delivery delay (poll interval, e.g., 2–5s); requires idempotent consumer.
- **Revisit Trigger:** > 500 events/sec sustained or ≥ 4 independent downstream consumers.
```

**Interview insight:** Stating a **revisit trigger** (*"When would we outgrow this?"*) immediately signals senior/SDE-2 judgment.

---

## 3. Running Productive Design Discussions

- **Share a 1–2 page pre-read 24 hours early** so reviewers think deeply instead of reacting defensively live.
- **Open with non-goals & constraints** before drawing boxes.
- **Separate *clarifying questions* from *objections*.**
- **Focus on invariants, failure modes, and data ownership** — not box colors or framework tribalism.
- **Capture decisions, owners, and open risks** before leaving the room (even a 5-bullet summary in the doc/channel).

**Disagree constructively:** Critique the *trade-off*, never the *person*:
> *"I see why Redis cache-aside helps read latency here. My concern is stale balance reads during transfers — can we restrict caching to read-only catalog data and keep ledger reads on PostgreSQL?"*

---

## 4. Cross-Team Collaboration (Full-Stack Reality)
As a Java + Angular full-stack engineer, you bridge gaps cleanly by:
- Agreeing on **OpenAPI/JSON contracts + error shapes** *before* parallel backend/frontend work starts.
- Confirming **authZ boundaries, pagination format, timezone format (ISO-8601 UTC), and currency representation (integer minor units or decimal strings — never floats)** up front.
- Sharing mock JSON fixtures or a stub endpoint so Angular work never blocks on backend completion.
- Involving QA/DevOps early on test data, staging env vars, DB migrations, and alert thresholds.
