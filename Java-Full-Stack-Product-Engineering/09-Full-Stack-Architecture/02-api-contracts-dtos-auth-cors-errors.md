# API Contracts, DTOs, Auth, JWT, CORS & Error Handling

## 1. Design Contract-First (OpenAPI)
Agree on request JSON, response JSON, status codes, pagination envelope, timestamps (**ISO-8601 UTC** with `Z`), and money (**string decimal or integer minor units**, never float!) *before* coding Angular & Spring Boot in parallel.

## 2. Consistent Error Shape (RFC 7807 `ProblemDetail`)
```json
{
  "type": "about:blank",
  "title": "Bad Request",
  "status": 400,
  "detail": "Validation failed",
  "errors": {
    "email": "must be a well-formed email address"
  }
}
```
Angular reads `err.error.errors` to highlight exact form controls while displaying a calm banner for `5xx` errors with a support `traceId`.

## 3. CORS + JWT Checklist
- Dev: use Angular **proxy config** (`proxy.conf.json`) forwarding `/api` → `http://localhost:8080` so cookies & requests behave just like same-origin prod!
- Prod cross-origin: explicitly list `allowedOrigins(["https://app.company.com"])`, `allowCredentials(true)`, expose needed headers (`X-Correlation-Id`), enable `.cors(...)` inside `SecurityFilterChain`.
- Keep **short-lived access JWT in memory**, **refresh token in `HttpOnly; Secure; SameSite` cookie**.
