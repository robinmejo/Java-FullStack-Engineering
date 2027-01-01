# OWASP Top 10 Mapped to Java / Spring Boot / Angular

| OWASP Risk | Real Example in Our Stack | Primary Fix |
|---|---|---|
| **A01 Broken Access Control** | `GET /api/v1/payslips/99` returns colleague's salary (IDOR!) | Verify ownership/tenant inside SQL `WHERE` + `@PreAuthorize` |
| **A02 Cryptographic Failures** | Plain SHA-256 passwords, HTTP instead of HTTPS, PII unencrypted | BCrypt/Argon2id, TLS 1.3, KMS encryption at rest |
| **A03 Injection** | String-concatenated JPQL/SQL, dynamic `ORDER BY`, raw HTML | Bound params, allowlists, Angular escaping |
| **A04 Insecure Design** | No rate limit on OTP, client-trusted checkout price | Threat model early; recompute totals server-side! |
| **A05 Security Misconfig** | Public `/actuator/env`, wildcard CORS + creds, stack traces in JSON | Deny-by-default security chain, internal actuator port |
| **A06 Vulnerable Components** | Outdated Spring/Jackson/Log4j/npm packages | Dependabot, Trivy, OWASP Dependency-Check |
| **A07 Auth Failures** | Long-lived JWT in `localStorage`, missing brute-force limit | Short JWT in memory + HttpOnly refresh rotation + rate limit |
| **A08 Software/Data Integrity** | Unsafe Java deserialization (`ObjectInputStream`), unsigned webhooks | JSON/Protobuf + HMAC signature check + pinned CI actions |
| **A09 Logging & Monitoring Failures** | Logging JWTs/passwords, OR zero audit logs on admin deletes | Redact secrets + immutable audit log + alerting |
| **A10 SSRF** | Server fetches user-supplied URL (`http://169.254.169.254/...` AWS metadata!) | Strict domain allowlist, block private/link-local IPs, IMDSv2! |
