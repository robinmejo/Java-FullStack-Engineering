# Problem Catalog

> Master index of coding exercises across Java, DSA, SQL, Spring Boot, Angular, Debugging, and Machine Coding. Populated progressively with **zero duplicates** and **no artificial quotas**.

## Status Legend
- `⬜ Not Started` · `🟨 Needed Hints/Solution` · `🟩 Solved Independently` · `⭐ Optimized & Mastered`

## Catalog Schema

| ID | Problem | Domain / Topic | Pattern | Difficulty | Prerequisite | Interview Relevance | Real-World Relevance | Status |
|---|---|---|---|---|---|---|---|---|
| JF-01 | [String Compression](java-fundamentals/01-string-compression-and-pool.md) ([Sol](solutions/java-fundamentals/01-string-compression-solution.md)) | 01 Core Java / Strings | Two-pass RLE + `StringBuilder` | Beginner–Intermediate | Strings & Pool | Med | High | `⬜` |
| OOP-01 | [Employee Payroll SOLID Refactor](oop/01-employee-payroll-solid-refactor.md) ([Sol](solutions/oop/01-employee-payroll-solution.md)) | 01 Core Java / OOP | Strategy + DIP + `BigDecimal` | Intermediate / Real-World | SOLID | High | High | `⬜` |
| COL-01 | [O(1) LRU Cache](collections/01-lru-cache-and-top-k-frequent.md) ([Sol](solutions/collections/01-lru-cache-solution.md)) | 01 Core Java / Collections | `HashMap` + Doubly-Linked List | Intermediate / SDE-2 | `HashMap` internals | High | High | `⬜` |
| STR-01 | [Employee Analytics Pipelines](streams/01-employee-analytics-pipelines.md) ([Sol](solutions/streams/01-employee-analytics-solution.md)) | 01 Core Java / Streams | `groupingBy` / `reduce` / tie-break | Intermediate | Stream API | High | High | `⬜` |
| CON-01 | [Bounded Blocking Queue](concurrency/01-bounded-blocking-queue-and-deadlock-fix.md) ([Sol](solutions/concurrency/01-bounded-queue-solution.md)) | 01 Core Java / Concurrency | `ReentrantLock` + `Condition` | Advanced / SDE-2 | Locks & JMM | High | High | `⬜` |
| SQL-01 | [Employee Ranking & Dedup](sql/01-employee-analytics-and-dedup.md) ([Sol](solutions/sql/01-employee-analytics-and-dedup-solution.md)) | 03 Databases / SQL | `LEFT JOIN`, `DENSE_RANK`, `NOT EXISTS`, Partial Unique Index | Intermediate / SDE-2 | Core SQL | High | High | `⬜` |
| SB-01 | [Fix N+1, Self-Invocation & Hikari](spring-boot/01-fix-n-plus-1-and-tx.md) ([Sol](solutions/spring-boot/01-fix-n-plus-1-and-tx-solution.md)) | 05 Spring Boot / JPA / Tx | DTO Projection, Proxy Fix, Outbox, `@Version` | Real-World / SDE-2 | Boot & JPA | High | High | `⬜` |
| ANG-01 | [Typeahead & JWT Refresh Interceptor](angular/01-typeahead-and-jwt-interceptor.md) ([Sol](solutions/angular/01-typeahead-and-jwt-interceptor-solution.md)) | 08 Angular / RxJS / Auth | `switchMap`, Signals, Single-Flight Refresh | Intermediate / SDE-2 | Angular HTTP & RxJS | High | High | `⬜` |
| DBG-01 | [Five Real Production Bugs](debugging/01-five-production-bugs.md) ([Sol](solutions/debugging/01-five-production-bugs-solution.md)) | Cross-Domain / Debugging | `BigDecimal`, `NOT IN`, Proxy, IDOR, `OnPush` | Real-World / SDE-2 | Core Stack | High | High | `⬜` |
| MC-01 | [Rate Limiter, Parking Lot & Splitwise](machine-coding/01-rate-limiter-and-parking-lot.md) ([Java](solutions/machine-coding/LldCoreSystemsSuite.java)) | 11 LLD / Machine Coding | Strategy, Per-Key Lock, Fake `Clock`, Two-Heap | Advanced / SDE-2 | Core Java & Concurrency | High | High | `⬜` |

> **Note:** Each batch adds its problem files under the matching category folder and full solutions strictly under `solutions/<category>/`, then registers every problem here with live relative links.
