# Technical Documentation, Code Reviews, PRs & Git Branching

## Learning Objectives
Write crisp **technical documentation**, run high-signal **code reviews and pull requests**, choose appropriate **Git branching strategies**, and communicate engineering updates clearly.

---

## 1. Technical Documentation That Engineers Actually Read

Write docs **at the point of decision**, keeping them short, structured, and version-controlled alongside code:

| Doc Type | Purpose | Ideal Length | Location |
|---|---|---|---|
| **README.md** | Setup, run, test, env vars, troubleshooting | 1–2 screens | Repo root / service root |
| **ADR (Architecture Decision Record)** | *Why* a decision was made & alternatives rejected | 1 page | `docs/adr/0001-*.md` |
| **API Contract (OpenAPI)** | Endpoints, DTO schemas, error codes, auth | Auto-generated + curated | `openapi.yaml` / Swagger |
| **Runbook** | How to diagnose & mitigate alerts at 2 AM | 1–2 pages | `docs/runbooks/` |
| **Mini Design Doc / RFC** | Align on risky changes *before* coding | 1–3 pages | `docs/rfcs/` |

> **Remember:** Code explains *what* the system does; docs and ADRs explain *why* it does it that way and what alternatives were intentionally rejected.

---

## 2. Pull Requests & High-Signal Code Reviews

### Authoring a Great PR
- **Keep PRs small** (ideally < 300–400 changed lines of logic; separate mechanical refactors from behavior changes).
- **Use a clear description:**
  - *What changed & why* (link ticket/ADR)
  - *Key design choices / trade-offs*
  - *How verified* (exact tests run; screenshots for Angular UI changes)
  - *Risk & rollback plan* (migrations, flags, breaking API changes)
- **Self-review your diff first** — remove stray logs, unused imports, commented-out code, and debug hacks before requesting reviewers.

### Reviewing Code Like an SDE-2
Review in **priority order** (never bikeshed formatting that Spotless/Prettier/Checkstyle should enforce):

1. **Correctness & Edge Cases:** Nulls, empty lists, boundary dates, rounding (`BigDecimal` vs `double` for money!), timezone bugs, off-by-one.
2. **Security & Access Control:** AuthZ checks on every resource (IDOR!), parameterized SQL, XSS in Angular (`bypassSecurityTrustHtml`), secrets/PII in logs.
3. **Data & Concurrency:** `@Transactional` boundaries, self-invocation, N+1 queries, missing indexes, race conditions, idempotency of retries.
4. **Reliability & Error Handling:** Timeouts on HTTP clients, swallowed exceptions, structured error responses, rollback safety.
5. **Maintainability & Tests:** Clear naming, cohesion, appropriate abstraction (no premature frameworks), tests covering *behavior & failure paths*.
6. **Nits (label explicitly):** Prefix optional polish with `nit:` so authors know what blocks merge vs. what doesn't.

**Comment tone examples:**
- ❌ *"Why did you do this? This is wrong."*
- ✅ *"Blocking: If two requests update this account concurrently, lost updates can occur because `balance` isn't guarded by `@Version` or `SELECT ... FOR UPDATE`. Could we add optimistic locking with a retry/409 test?"*

See [how-to-review-code.md](../question-skills/how-to-review-code.md) for a printable checklist.

---

## 3. Git Branching Strategies

| Strategy | How It Works | Best For | Trade-offs |
|---|---|---|---|
| **Trunk-Based Development** | Short-lived branches (<1–2 days) merged frequently to `main`; risky work behind feature flags | Product teams with strong CI/CD & automated tests | Requires discipline, solid tests, and feature flags |
| **GitHub Flow** | `main` always deployable; feature branches → PR → CI → review → merge → deploy | Most modern Spring Boot / Angular product teams | Simple; needs rollback/flag plan for big changes |
| **GitFlow** | `main`, `develop`, `feature/*`, `release/*`, `hotfix/*` | Scheduled/versioned releases (desktop, regulated multi-version apps) | Higher merge-conflict overhead; slower feedback |

**Common mistake:** Letting a feature branch drift for 3 weeks, creating a painful merge conflict and a 2,500-line PR nobody can review properly. Rebase/merge from `main` daily and slice features vertically.

---

## 4. Clear Engineering Communication
When sharing status, risks, or blockers, use **Context → Impact → Options → Ask**:
> *"Context: Staging load test hit HikariCP pool exhaustion at 150 RPS. Impact: Blocks Friday's release. Cause: External KYC client has no read timeout, holding DB transactions open. Options: (A) Move HTTP call outside `@Transactional` + 2s timeout (recommended, ~4h); (B) Double pool size (hides symptom, risks DB saturation). Ask: Agree to ship Option A and verify tomorrow morning?"*
