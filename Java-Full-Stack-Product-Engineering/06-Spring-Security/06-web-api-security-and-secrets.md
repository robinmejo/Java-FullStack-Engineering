# Web & API Security: CORS, CSRF, XSS, SQLi, Headers, Rate Limiting & Secrets

| Threat / Control | What Happens | Concrete Spring Boot + Angular Defense |
|---|---|---|
| **CORS** | Browser blocks JS reading cross-origin API responses unless server opts in | Explicit `allowedOrigins` (never `*` with `allowCredentials(true)`!); enable `.cors(...)` inside `SecurityFilterChain` so preflight `OPTIONS` succeeds! |
| **CSRF** | Malicious site tricks browser into sending cookies automatically | `SameSite=Lax/Strict` cookies + CSRF token for cookie-auth endpoints; note pure `Authorization: Bearer` header isn't auto-sent by browsers, **but cookie-based `/auth/refresh` IS!** |
| **XSS** | Attacker injects script stealing DOM/tokens | Angular auto-escapes interpolation; **never** misuse `bypassSecurityTrustHtml`; strict **CSP** header; keep tokens out of `localStorage` |
| **SQL Injection** | Untrusted input alters SQL structure | Always `PreparedStatement` / JPA bound params; **allowlist** dynamic `ORDER BY` columns |
| **Security Headers** | Clickjacking, MIME-sniffing, downgrade attacks | HSTS, `X-Content-Type-Options: nosniff`, `frameOptions.deny()`, `Content-Security-Policy`, `Referrer-Policy` |
| **Rate Limiting** | Brute-force login, credential stuffing, DoS | Bucket4j / Redis / API Gateway per-IP + per-account limits on `/auth/login`, `/auth/refresh`, `/forgot-password` |
| **Secrets Mgmt** | Keys leaked in Git or Docker image layers | Inject via env vars / Vault / AWS Secrets Manager; rotate immediately on suspected leak; scan commits with secret scanners |

*(Deep threat modeling & full OWASP Top 10 coverage continue in Domain 15 — Batch 11.)*
