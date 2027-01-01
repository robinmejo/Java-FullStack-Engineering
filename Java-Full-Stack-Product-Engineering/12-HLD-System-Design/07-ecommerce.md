# HLD 07 — E-Commerce Platform (Amazon Core)

## 1. Architecture Diagram
![E-Commerce Platform (Amazon Core) Architecture](../assets/system-design/hld-07-ecommerce.svg)

## 2. Functional Requirements
- Product catalog & faceted search, shopping cart, checkout, inventory reservation, payment, order tracking, admin.

## 3. Non-Functional Requirements
- Zero overselling; strong consistency on checkout/payment; eventual consistency ok on search index & reviews.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- High read/browse ratio (~100:1 vs checkout), massive spiky flash-sale bursts on checkout!

## 5. API Design
- `GET /api/v1/products?q=...` · `POST /api/v1/cart/items` · `POST /api/v1/orders` (`Idempotency-Key`)

## 6. Data Modeling & Database Selection
- `products`, `inventory(sku, warehouse_id, available, reserved, version)`, `orders`, `order_items(unit_price_snapshot)`, `outbox_events`.

**Database choice:** PostgreSQL (orders, inventory, payments ACID), OpenSearch (faceted catalog search), Redis (carts + hot catalog cache), Kafka (event sync).

## 7. Components & Responsibilities
- API Gateway, Catalog/Search Svc, Cart Svc, Order/Checkout Orchestrator, Inventory Svc, Payment Svc, Notification/Shipping Svcs.

## 8. Data Flow (Read & Write Paths)
- Search hits OpenSearch → checkout checks `Idempotency-Key` → reserves inventory atomically → creates `PENDING` order + outbox → Payment Svc charges → commits stock & notifies.

## 9. Synchronous vs. Asynchronous Communication
- Checkout/stock reserve sync; search indexing, emails, shipping label creation, and analytics async via Kafka + Outbox.

## 10. Caching Strategy
- CDN caches static product pages/images; Redis caches cart & hot SKU metadata (NEVER cache final checkout stock truth!).

## 11. Scaling Strategy
- Shard orders by `user_id`, search index horizontally scaled with replicas, read replicas for catalog browsing.

## 12. Security Boundaries
- Never trust client-sent price/discount — **always recompute server-side!** OWASP authZ on order ownership.

## 13. Failure Scenarios & Recovery
- Payment timeout → keep order `PENDING_VERIFICATION`, release reservation ONLY after reconciling PSP status!

## 14. Bottlenecks
- Flash-sale hot SKU row contention in DB (fix: waiting room, atomic conditional update, or sharded inventory buckets!).

## 15. Trade-Offs
- Strong stock reserve prevents overselling vs. slight checkout latency & TTL reaper complexity.

## 16. Interview Follow-Up Questions
- Multi-warehouse split shipment, returns/refunds Saga, abandoned cart cleanup, coupon race conditions.
