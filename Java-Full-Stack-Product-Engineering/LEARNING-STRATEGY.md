# Learning Strategy — Building Genuine Engineering Mastery

> **Goal:** Move from *"I recognize that term from work"* to *"I can design it from scratch, implement it cleanly, debug it under pressure, and explain the trade-offs in a product-company interview."*

---

## 1. The 4-Step Retention Loop (Per Topic)

1. **Read Actively (20% of time):** For every concept, pause after **Concept** and **Why it matters** and predict *how* you would solve the problem before reading **Internal working**.
2. **Implement & Break It (40% of time):** Type the example yourself. Then intentionally break one assumption (remove `@Transactional`, omit `hashCode()`, drop a composite index column, skip `takeUntilDestroyed()`) and observe the exact failure.
3. **Explain Without Notes — Feynman Test (20% of time):** Close the file and explain the mechanism out loud in 2–3 minutes as if mentoring a junior engineer or answering an interviewer. Where you stumble is your exact gap.
4. **Spaced Recall (20% of time):** Revisit each topic at **Day 1 → Day 3 → Day 7 → Day 21 → Day 45** using `19-Revision/` and `assessments/` without rereading the full guide first.

---

## 2. How to Practice Coding Without Becoming AI-Dependent

| Stage | Time Box | Allowed Help |
|---|---|---|
| **Stage 1: Clarify & Brute Force** | 10 min | Paper/whiteboard only. Clarify constraints, edge cases, and write down the brute-force complexity. |
| **Stage 2: Independent Solve** | 20–25 min | No hints, no AI, no solution peeking. Run your mental dry run on small & edge inputs. |
| **Stage 3: Progressive Hints** | +10 min | Open **Hint 1** only; re-attempt. Open **Hint 2** only if still stuck. |
| **Stage 4: Solution Review & Re-code** | 15 min | Compare approach, bottlenecks, and code cleanliness against `coding-practice/solutions/`. Close it and re-implement cleanly from memory 48 hours later. |

> **Golden Rule:** Never mark a problem *"Mastered"* on the day you read its solution. Mark it *"Solved independently"* only when you produce optimal working code with accurate complexity and edge cases cold.

---

## 3. Turning Daily Work Into SDE-2 Interview Capital

While reading this repository, continuously attach real production stories from your ~5 years of experience:
- **Every bug you fix** → Note: symptom, wrong assumption, actual root cause, how you proved it, and the guardrail you added.
- **Every PR you review** → Note: readability, edge-case, concurrency, SQL, security, and maintainability improvements.
- **Every design discussion** → Write a 1-page mini-ADR documenting options considered, chosen path, and rejected trade-offs.

---

## 4. Signals You Are Ready for SDE-2 Interviews

- You can narrate **why** an approach works internally before naming a framework annotation.
- You immediately check **edge cases, concurrency, failure modes, and security** instead of stopping at the happy path.
- You can code clean Java solutions for Medium DSA problems in **30–40 min** with full dry runs.
- You can design an extensible LLD class structure in **45–60 min** and defend every interface and pattern.
- You can drive a 45-minute HLD conversation with capacity math, schema, API contracts, caching, sharding, and failure recovery.
- You ask **sharp clarifying questions** instead of coding silently on hidden assumptions.

See [question-skills/README.md](question-skills/README.md) to sharpen technical communication and question quality right away.
