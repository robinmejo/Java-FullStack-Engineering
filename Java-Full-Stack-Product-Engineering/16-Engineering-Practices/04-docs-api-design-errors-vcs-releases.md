# Docs, API Design, Error Handling, VCS & Release Management

- **REST API Craft:** Plural nouns (`/employees`), proper HTTP verbs & idempotency (`GET`/`PUT`/`DELETE` idempotent; `POST` needs `Idempotency-Key` when retryable!), consistent `ProblemDetail` errors, bounded pagination, UTC ISO-8601 timestamps, integer minor-unit/string-decimal money.
- **Release safety:** Semantic/dated release tags, **Expand-and-Contract** DB migrations, feature flags decoupling *deploy* from *release*, automated rollback trigger if 5xx/p95 breaches SLO.
