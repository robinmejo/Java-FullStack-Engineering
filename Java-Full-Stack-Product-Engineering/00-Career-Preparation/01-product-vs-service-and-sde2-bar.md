# Product-Based vs. Service-Based Companies & the SDE-1 → SDE-2 Bar

## Learning Objectives
By the end of this guide, you will understand how engineering expectations shift between service-based and product-based organizations, precisely what differentiates an **SDE-1** from an **SDE-2**, and how to position ~5 years of enterprise Java/Angular experience convincingly.

---

## 1. Product-Based vs. Service-Based Companies

**Concept:** The core difference is **who owns the long-term outcome of the software** — its revenue, uptime, latency, security, evolution, and maintainability.

| Dimension | Service-Based / Client-Delivery Model | Product-Based Company |
|---|---|---|
| **Primary goal** | Deliver agreed scope within budget/timeline for an external client | Grow, scale, and continuously improve a proprietary product |
| **Definition of done** | Ticket signed off / UAT passed / release handed over | Feature adopted in prod, metrics healthy, alerts quiet, code maintainable for years |
| **Technical depth** | Often broad exposure across client stacks & CRs | Deep ownership of internals, performance, scalability, reliability, and trade-offs |
| **Ambiguity** | Frequently translated into detailed specs by BAs/leads | Engineers help refine ambiguous product goals into concrete specs & NFRs |
| **Engineering bar** | Delivery speed & adherence to client standards | Problem-solving (DSA), OO/LLD modularity, HLD trade-offs, testing, prod ownership |
| **Cost of bad design** | Often absorbed as future CRs or next project phase | Paid daily by the *same team* via outages, slow deploys, and high latency |

**Why it matters:** Many engineers with 5 years in service/enterprise environments *already work hard and build real software*, yet stumble in product-company interviews because they frame work around **tasks executed** (*"I developed 12 REST APIs"*) instead of **problems solved, trade-offs made, and measurable outcomes**.

---

## 2. SDE-1 vs. SDE-2 Expectations

| Capability | SDE-1 (Entry / Early) | SDE-2 (Experienced / Product Bar) |
|---|---|---|
| **Scope** | Well-defined task or small component | Entire feature or small service, end to end |
| **Ambiguity** | Needs clear specs; asks when blocked | Clarifies ambiguity proactively; writes short design notes before coding |
| **Code quality** | Works for happy path; may need heavy PR rework | Clean, modular, testable, handles edge cases, concurrency, errors, security |
| **Debugging** | Asks senior after initial error | Isolates root cause systematically using logs, metrics, SQL plans, debuggers |
| **Design** | Implements given design | Designs modules/APIs/schemas, compares 2+ options, justifies trade-offs |
| **Testing** | Basic happy-path unit tests | Meaningful unit, integration, contract, and failure-path tests |
| **Production** | Limited on-call / prod visibility | Monitors rollouts, owns alerts, writes blameless RCAs, prevents recurrence |
| **Influence** | Focused on own tickets | Unblocks peers, gives strong PR reviews, pushes back sensibly on bad scope |

**Interview insight:** Interviewers calibrating for SDE-2 listen for three signals in *every* round:
1. **Autonomy:** Did you clarify requirements, spot risks, and drive closure without hand-holding?
2. **Depth:** Do you know *what happens beneath the annotation* (JVM, SQL planner, Spring proxies, browser event loop)?
3. **Judgment:** Can you name **two** viable approaches and explain why yours fits *today's* constraints better?

---

## 3. Turning Enterprise Experience Into Product-Ready Stories

**Weak framing (task list):**
> *"I worked on a Spring Boot and Angular employee portal, wrote JPA repositories, integrated JWT login, and fixed SonarQube issues."*

**Strong SDE-2 framing (STAR + Engineering Depth):**
> *"Our HR portal's employee-search endpoint took ~4s at 50k rows because Hibernate triggered N+1 queries on department/role relations and filtered unindexed `LOWER(name)` predicates. I profiled the SQL, replaced the loop with a DTO projection + covering/trigram index plan, added keyset/indexed pagination, and locked down regression with a Testcontainers integration test — dropping search latency from seconds to low double-digit ms while preserving RBAC filtering. (Use your own verified metrics — never fabricate numbers!)"*

**Common mistake:** Assuming years of experience automatically equals SDE-2 readiness. Product companies evaluate *scope, rigor, and demonstrated judgment*, not calendar tenure.

---

## 4. Self-Assessment
1. Pick one feature you built recently. Can you explain **every NFR** (latency, volume, authZ, failure mode, audit) it needed?
2. What is one technical decision you *disagreed* with at work, and how did you frame trade-offs?
3. If your top endpoint slowed down by 10x tomorrow, what are the first 5 concrete checks you would run?
