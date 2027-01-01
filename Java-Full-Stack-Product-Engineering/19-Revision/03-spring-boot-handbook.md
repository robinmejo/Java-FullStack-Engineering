# Spring Boot, JPA & Transactions Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Auto-config** | `AutoConfiguration.imports` + `@ConditionalOn*` — inspect with `--debug`. |
| **Must-set prod YAML** | `open-in-view: false`, `ddl-auto: validate`, `shutdown: graceful`, `max-page-size: 100`. |
| **N+1 fixes** | DTO projections (best w/ pagination!), `JOIN FETCH`, `@EntityGraph`, `@BatchSize`. |
| **`IDENTITY` vs `SEQUENCE`** | `IDENTITY` disables JDBC batch inserts in Hibernate — use `SEQUENCE` for bulk PG writes! |
| **`@Transactional` rules** | Rolls back unchecked only by default; keep HTTP/Kafka calls **outside** DB tx! |

- **Deep Dive Reference:** [Open Full Domain Guide](../05-Spring-Boot/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
