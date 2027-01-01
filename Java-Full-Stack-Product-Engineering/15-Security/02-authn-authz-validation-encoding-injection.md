# Input Validation, Output Encoding, SQLi, XSS & CSRF

- **Validate on server ALWAYS** (allowlist format, length, numeric bounds, enum values — client validation is UX only!).
- **SQL Injection:** Parameterized queries (`PreparedStatement` / JPA `:param`); allowlist dynamic sort columns (`Map.of("name", "fullName")`).
- **XSS:** Context-aware output encoding (Angular handles interpolation automatically); ship strict `Content-Security-Policy`; avoid `bypassSecurityTrust*`.
- **CSRF:** `SameSite=Lax/Strict` cookies + CSRF tokens on state-changing cookie-authenticated endpoints (including `/auth/refresh`!).
