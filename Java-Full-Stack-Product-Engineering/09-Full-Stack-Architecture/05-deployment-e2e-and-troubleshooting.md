# Deployment, E2E Testing & Full-Stack Troubleshooting

## 1. Production Deployment Topology (Single Origin)
- **Nginx (or AWS CloudFront + ALB):**
  - `/` → Serves Angular static build (`try_files $uri $uri/ /index.html;` so deep links like `/employees/42` work on hard refresh!) with `Cache-Control: immutable` on hashed JS/CSS and `no-cache` on `index.html`!
  - `/api/` → Proxies to Spring Boot containers (same origin = zero CORS headaches!).
- **Database migrations:** Run **Flyway / Liquibase** before new pods handle traffic (Expand-and-Contract safe!).

## 2. E2E Testing (Playwright / Cypress)
Keep E2E tests focused on **critical user journeys** (login → create employee → search → logout → unauthorized access blocked) rather than duplicating every unit test — fast, stable, high confidence.

## 3. Troubleshooting Checklist ("Button Does Nothing!")
1. **Browser Console:** JS runtime error or CSP violation?
2. **Network Tab:** Did HTTP leave? Check exact URL, status (`401`/`403`/`404`/`400`/`500`), CORS preflight `OPTIONS`, request JSON, and `X-Correlation-Id`.
3. **Spring Boot Logs (grep `traceId`):** Exception, validation detail, SQL count/bind params?
4. **PostgreSQL:** Verify row state, constraints, and `pg_stat_activity` for blocked locks.
