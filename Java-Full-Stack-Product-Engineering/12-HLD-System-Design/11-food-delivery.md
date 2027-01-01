# HLD 11 — Food Delivery Platform (DoorDash / Swiggy)

## 1. Architecture Diagram
![Food Delivery Platform (DoorDash / Swiggy) Architecture](../assets/system-design/hld-11-food-delivery.svg)

## 2. Functional Requirements
- Restaurant discovery by geo/cuisine/open-now, menu cart, order Saga, courier dispatch, live map tracking, ETA.

## 3. Non-Functional Requirements
- Fast search (<200ms); reliable order transitions; resilient tracking even on flaky mobile networks.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- High dinner/lunch peak spikes (5–10× off-peak traffic!).

## 5. API Design
- `GET /api/v1/restaurants?lat=&lng=` · `POST /api/v1/orders` · WS `/ws/orders/{id}/tracking`

## 6. Data Modeling & Database Selection
- `restaurants`, `menu_items`, `orders`, `deliveries(order_id, courier_id, status, eta)`, `order_events`.

**Database choice:** OpenSearch (geo + cuisine search), PostgreSQL (orders/menus/payments ACID), Redis (courier geo/H3 + carts), Kafka (events).

## 7. Components & Responsibilities
- Catalog/Geo Search, Order State Machine, Payment Adapter, Courier Dispatch Engine, Live Tracking WS, ETA Predictor.

## 8. Data Flow (Read & Write Paths)
- Search hits OpenSearch → checkout places order + restaurant webhook → on accept, Dispatch matches nearest courier → courier GPS streams via WS/Redis to customer map.

## 9. Synchronous vs. Asynchronous Communication
- Order placement sync; restaurant push, courier dispatch retries, analytics, and ETA retraining async.

## 10. Caching Strategy
- Redis caches popular nearby menus (invalidate on restaurant menu edit!) and live courier coords.

## 11. Scaling Strategy
- Regional partitioning by city; autoscale ahead of predictable meal-time peaks.

## 12. Security Boundaries
- Mask customer/courier phone numbers; server-side price/coupon/delivery-fee validation.

## 13. Failure Scenarios & Recovery
- No courier accepts → widen radius progressively, increase surge incentive, alert ops before timeout cancel.

## 14. Bottlenecks
- Dinner-rush surge overwhelming single restaurant tablet / payment gateway (rate-limit/throttle restaurant intake!).

## 15. Trade-Offs
- Batching 2 nearby orders improves unit economics at slight ETA trade-off.

## 16. Interview Follow-Up Questions
- Out-of-stock item mid-prep substitution flow, COD vs online payment reconciliation, kitchen prep-time ML.
