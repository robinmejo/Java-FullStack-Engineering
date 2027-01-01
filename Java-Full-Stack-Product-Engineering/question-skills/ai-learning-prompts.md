# Reusable AI Learning Prompts (11 Engineering Domains)

> **Rule for using AI effectively:** Use AI as a **Socratic senior mentor** that challenges your reasoning — **never** as a solution vending machine that robs you of learning. Paste your own attempt first whenever practicing!

---

## 1. Core Java & JVM
```text
Act as a senior Java 21 architect. Explain [CONCEPT, e.g., ConcurrentHashMap computeIfAbsent / G1GC / JMM happens-before].
Cover: (1) problem it solves, (2) internal working step-by-step, (3) Java Language Spec guarantee vs HotSpot JDK 21 implementation detail, (4) a subtle production bug developers hit with it, (5) a 2-level code example (simple + production-safe), and (6) 3 SDE-2 follow-up questions. Do NOT give shallow bullet definitions. Wait for my answers to the follow-up questions before revealing yours.
```

## 2. Spring Framework, Boot, JPA & Security
```text
Act as a Spring Boot 3.4 / Spring Security 6.4 expert. Walk me through what happens internally for [SCENARIO, e.g., @Transactional propagation REQUIRES_NEW / JWT validation inside SecurityFilterChain / Hibernate dirty checking].
Show the exact proxy/filter execution order, what happens on failure/rollback, one common mistake with a broken code snippet and fixed snippet, and how I would prove the behavior using a JUnit 5 or integration test.
```

## 3. SQL & Database Internals
```text
Act as a PostgreSQL 16 database engineer. Teach me [CONCEPT, e.g., composite index leftmost prefix / MVCC snapshot isolation / recursive CTE / window frames].
Provide: (1) minimal CREATE TABLE + sample INSERTs, (2) a realistic business query, (3) expected output table, (4) step-by-step logical execution order, (5) edge cases (NULLs, duplicates, ties), (6) index implications, and (7) note any syntax or locking difference in MySQL 8.4. Clearly label any execution plan explanation as illustrative rather than fabricated EXPLAIN output.
```

## 4. Angular & TypeScript
```text
Act as an Angular 19+ & TypeScript 5 architect (DO NOT use React examples). Explain [CONCEPT, e.g., Signals vs RxJS BehaviorSubject / switchMap vs exhaustMap / OnPush & Zoneless change detection / functional HTTP interceptor for JWT refresh].
Show realistic standalone component .ts, .html, and service code, highlight memory-leak or change-detection pitfalls, and give me 1 small debugging exercise without immediately giving the fix.
```

## 5. DSA (Hint-First Coaching — No Spoiling!)
```text
Act as a product-company SDE-2 DSA interviewer. Here is the problem: [PASTE PROBLEM].
Here are my clarifying questions and brute-force idea: [MY ATTEMPT].
Do NOT give me the optimal code or solution yet.
1. Evaluate my clarifying questions (what did I miss?).
2. Confirm whether my brute-force complexity is right.
3. Give me ONE small hint toward the bottleneck/pattern only.
Wait for my reply before giving another hint or reviewing code.
```

## 6. Debugging Assistant
```text
Help me debug systematically — do NOT guess randomly or rewrite my whole class.
Stack: [e.g., Java 21, Spring Boot 3.4, PG 16, Angular 19]
Observed error / symptom: [REDACTED ERROR + INNERMOST Caused by:]
What I expected: [...]
What I already checked/ruled out: [...]
Give me: (1) the top 3 ranked hypotheses, (2) one concrete command/log/breakpoint test to confirm or eliminate each, and (3) what evidence I should paste back next.
```

## 7. Code Review Simulator
```text
Act as a strict but constructive SDE-2 reviewer at a product company. Review this diff for:
1. Correctness & edge cases
2. Security / authZ / IDOR / injection
3. Transaction boundaries, N+1, indexes, concurrency, idempotency
4. Error handling, timeouts & observability
5. Tests missing (happy path & failure paths)
Label each finding as blocking / suggestion / question / nit, and ignore trivial formatting. Here is the code: [CODE]
```

## 8. Low-Level Design (LLD)
```text
Act as an LLD interviewer. I am designing [SYSTEM, e.g., Movie Ticket Booking / Rate Limiter].
First, give me the ambiguous 2-line prompt and play the role of the interviewer answering my clarifying questions. Do NOT dump a class diagram or solution yet. Once I propose entities, responsibilities, interfaces, patterns, and concurrency handling, critique my design for SOLID violations, extensibility, race conditions, and testability.
```

## 9. High-Level Design (HLD / System Design)
```text
Act as a Staff Engineer conducting a 45-minute SDE-2 System Design interview for [SYSTEM].
Keep it interactive: force me to drive FRs, NFRs, capacity math, API design, DB choice/schema, bottlenecks, caching, scaling, and failure recovery. Challenge weak assumptions ("What happens if Redis goes down? What if the write hits 10x peak on a hot key?"). Score my design honestly at the end using an SDE-2 rubric.
```

## 10. DevOps & Cloud
```text
Act as a DevOps/SRE engineer. Review this [Dockerfile / docker-compose.yml / K8s manifest / GitHub Actions workflow / Terraform snippet] for: security (non-root user, secrets, minimal base image), layer caching, health/readiness probes, resource limits, graceful shutdown (SIGTERM), and rollback safety. Explain the "why" behind each fix.
```

## 11. Application Security
```text
Act as an AppSec engineer reviewing this feature design: [SUMMARY].
Perform a concise threat model (assets, trust boundaries, entry points) mapped to OWASP Top 10 categories — especially Broken Access Control/IDOR, Injection, Auth/JWT flaws, SSRF, CSRF/XSS, sensitive data exposure, and secrets handling. Suggest concrete defensive code or config changes and one security test per high-risk threat.
```
