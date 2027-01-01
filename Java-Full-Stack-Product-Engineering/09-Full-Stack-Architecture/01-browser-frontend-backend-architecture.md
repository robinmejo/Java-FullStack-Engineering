# Browser, Frontend & Backend Architecture

## 1. What Happens in the Browser First
1. **DNS + TCP + TLS 1.3** resolves `app.company.com`.
2. **CDN / Reverse Proxy (Nginx/CloudFront)** serves hashed immutable Angular static bundles (`main.<hash>.js`, `styles.<hash>.css`).
3. **Browser Engine** parses HTML → builds DOM/CSSOM → executes Angular JS (main thread event loop!) → renders first paint.
4. **Same-Origin Policy:** JS on `https://app.company.com` can freely read responses from the same origin, while calls to `https://api.company.com` require explicit **CORS** headers. *(Serving both behind one reverse proxy `/api/*` eliminates CORS preflights in production!)*

## 2. Clean Layer Boundaries
- **Angular Frontend:** Presentation, accessibility, form UX, optimistic/loading/error states, client caching. **Never** a security or source-of-truth boundary!
- **Spring Boot Backend:** AuthN/AuthZ, domain invariants, transactions, idempotency, rate limits, integration, audit logs.
- **PostgreSQL Database:** Durable source of truth, constraints, indexes, ACID concurrency control.
