# How to Ask Better Questions: Spring Boot

## Prompt Examples

- **Request flow:** "Trace this Spring Boot endpoint from HTTP filters through binding, validation, controller, service, repository, transaction, SQL, and response."
- **Feature implementation:** "Help me implement [business behavior] as an exercise. First ask about authorization, validation, error semantics, idempotency, transaction boundary, pagination, and performance. Give hints before code."
- **JPA diagnosis:** "Given entity mappings and SQL logs, identify whether this is N+1, incorrect fetch scope, or another issue. Recommend a query strategy and integration test."
- **Debugging:** "Analyze the sanitized stack trace and configuration. Rank hypotheses, identify evidence to collect, and propose the smallest safe fix."
- **API review:** "Review DTOs, status codes, validation, error format, compatibility, and security. Do not expose persistence entities."
- **Interview:** "Interview me on Spring Boot, JPA, and transactions one question at a time; ask follow-ups about proxies and production behavior."

Include Boot, JDK, Hibernate, and database versions plus the request/response contract. Never include secrets or real customer data.
