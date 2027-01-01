# Project 3 — Full-Stack E-Commerce Application

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
Complete storefront + admin console (**Java 21, Spring Boot, PostgreSQL 16, Redis 7, Angular 19+**) demonstrating **catalog search, carts, atomic inventory reservation, checkout, simulated payment, and order tracking**.

## 2. Business Problem
Support smooth shopping UX while guaranteeing zero overselling, server-side price integrity, and fast search.

## 3. Functional Requirements
- Product catalog/categories/search, cart management, checkout with server-side totals, stock reservation, payment simulation, order tracking lifecycle, admin catalog/order console.

## 4. Non-Functional Requirements
- Read-heavy browsing p95 < 150ms; strict zero overselling on checkout; resilient cart sessions.

## 5. Roles & Permissions
- `CUSTOMER` (browse, cart, own orders) · `ADMIN` (catalog, stock, order fulfillment).

## 6. Architecture Diagram
![Full-Stack E-Commerce Application Architecture](../../assets/projects/p3-ecommerce-arch.svg)

## 7. Component Responsibilities
- Angular Storefront & Admin lazy routes; Catalog Service; Redis Cart; Order/Checkout Service; Atomic Inventory Updater; Payment Simulator; Outbox Email Notifier.

## 8. Database Schema (PostgreSQL 16)
```sql
CREATE TABLE products (
    product_id  BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    sku         VARCHAR(40) NOT NULL UNIQUE,
    name        VARCHAR(200) NOT NULL,
    price_cents BIGINT NOT NULL CHECK (price_cents >= 0),
    active      BOOLEAN NOT NULL DEFAULT TRUE
);
CREATE TABLE inventory (
    product_id BIGINT PRIMARY KEY REFERENCES products(product_id),
    available  INT NOT NULL CHECK (available >= 0),
    reserved   INT NOT NULL CHECK (reserved >= 0),
    version    BIGINT NOT NULL DEFAULT 0
);
CREATE TABLE orders (
    order_id    UUID PRIMARY KEY,
    user_id     BIGINT NOT NULL,
    state       VARCHAR(24) NOT NULL,
    total_cents BIGINT NOT NULL CHECK (total_cents >= 0),
    created_at  TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE order_items (
    order_id         UUID NOT NULL REFERENCES orders(order_id),
    product_id       BIGINT NOT NULL REFERENCES products(product_id),
    quantity         INT NOT NULL CHECK (quantity > 0),
    unit_price_cents BIGINT NOT NULL, -- historical snapshot!
    PRIMARY KEY (order_id, product_id)
);
```

## 9. ER Diagram
![Full-Stack E-Commerce Application ER Diagram](../../assets/projects/p3-ecommerce-er.svg)

## 10. API Specification
- `GET /api/v1/products?q=&category=&page=` · `POST /api/v1/cart/items` · `POST /api/v1/orders` (`Idempotency-Key`) · `GET /api/v1/orders/{id}` · `POST /api/v1/admin/products`

## 11. Authentication & Authorization
JWT + RBAC separating public catalog browse from authenticated cart/orders and `ROLE_ADMIN` endpoints.

## 12. Backend Implementation (Spring Boot / Java 21)
```java
// Never trust client-supplied prices! Recompute total from DB and reserve atomically:
int updated = jdbc.update("""
    UPDATE inventory SET available = available - ?, reserved = reserved + ?, version = version + 1
    WHERE product_id = ? AND available >= ?
    """, qty, qty, productId, qty);
if (updated == 0) throw new OutOfStockException(productId);
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Angular storefront with Signals cart badge, debounced product search, guarded checkout, order-tracking timeline stepper, lazy-loaded Admin dashboard.

## 14. Validation & Error Handling
Positive quantities, max cart items, server-side recomputed totals & discounts, strict order state machine guards.

## 15. Unit Tests
Order state transitions, cart total rounding, coupon eligibility rules, server-side price snapshot.

## 16. Integration Tests
Testcontainers PG: **50 concurrent checkout requests for 5 items → strictly 5 succeed, 45 receive `409 OutOfStock`!**

## 17. End-to-End Tests
Browse → add to cart → checkout → simulated payment → order status history visible.

## 18. Docker & Local Compose
Compose stack: Angular Nginx + Spring Boot + PostgreSQL 16 + Redis 7.

## 19. CI/CD Pipeline
GitHub Actions running backend tests, frontend build/tests, Docker build & CVE scan.

## 20. Deployment Strategy
CDN + S3 for product images (pre-signed admin uploads); CloudFront/ALB for SPA + API.

## 21. Logging & Monitoring
Track cart conversion funnel, checkout latency, out-of-stock 409 spikes, and stuck `PENDING` orders alert.

## 22. Performance Considerations
Redis cache-aside for hot catalog pages (with jittered TTL); GIN/trigram or OpenSearch index for text search.

## 23. Security Controls
Recompute all prices server-side, verify order ownership on every read, rate-limit checkout bots.

## 24. Failure Scenarios
Abandoned reservation cleanup job (releases `reserved → available` after TTL); payment failure compensates stock cleanly.

## 25. Troubleshooting Guide
Reconcile `inventory.reserved` against active `HELD` orders if counts drift.

## 26. Key Trade-Offs
Reserve at checkout (not add-to-cart) prevents hoarding DoS; snapshot `unit_price_cents` onto `order_items` guarantees invoice immutability.

## 27. Future Enhancements
Multi-warehouse allocation, OpenSearch faceted search, reviews/ratings, returns & refunds Saga.

## 28. How to Explain This Project in an SDE-2 Interview
Highlight **atomic conditional SQL stock updates**, price snapshotting, and TTL reservation cleanup!
