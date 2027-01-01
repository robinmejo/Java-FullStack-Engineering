# HLD 06 — Uber (Geospatial Dispatch & Tracking)

## 1. Architecture Diagram
![Uber (Geospatial Dispatch & Tracking) Architecture](../assets/system-design/hld-06-uber.svg)

## 2. Functional Requirements
- Driver GPS updates every ~4s, nearby drivers search, fare/ETA estimate, ride match & atomic accept, live tracking.

## 3. Non-Functional Requirements
- Match latency < 1–2s; strict zero double-booking of driver; high write ingestion of GPS pings.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- ~1M active drivers × 1 ping/4s = **~250,000 GPS writes/sec** (mostly ephemeral current location!).

## 5. API Design
- `POST /api/v1/drivers/location` · `POST /api/v1/rides/estimate` · `POST /api/v1/rides`

## 6. Data Modeling & Database Selection
- Ephemeral Redis/in-memory **H3 Hex Grid** (`h3_cell → Set<driver_id>`); durable PG `trips(id, rider_id, driver_id, state, fare_cents)`.

**Database choice:** Redis/in-memory geospatial index (**H3 / Geohash**) for live mutable pings; PostgreSQL for durable trip/billing ACID state.

## 7. Components & Responsibilities
- Location Ingestion Service, Geospatial H3 Index, Dispatch Matcher, Surge Pricing Engine, Trip State Machine, ETA/Routing Engine (OSRM/Valhalla).

## 8. Data Flow (Read & Write Paths)
- Rider requests ride → query k-ring H3 cells around pickup → rank top candidates by **actual road ETA** (not just straight-line!) → send offer sequentially/batch → atomic accept locks driver → persist trip.

## 9. Synchronous vs. Asynchronous Communication
- Ride request & accept sync; GPS analytics, fraud detection, and receipt emails async via Kafka.

## 10. Caching Strategy
- Hot driver coordinates live purely in memory/Redis with 30s TTL (stale disconnected drivers drop out automatically!).

## 11. Scaling Strategy
- Partition Location Service regionally by **city / H3 cell** (rides rarely cross continents!).

## 12. Security Boundaries
- Driver/rider spoofing checks, anonymized phone proxy numbers, trip encryption, fine-grained RBAC.

## 13. Failure Scenarios & Recovery
- Dispatch cell node crash → rebuild live index within 4s straight from incoming driver GPS pings!

## 14. Bottlenecks
- Stadium/concert surge hotspot overwhelming one H3 cell → rate-limit + async batch matching.

## 15. Trade-Offs
- H3 hexagons give uniform neighbor distances vs. square Geohash distortion near edges/poles.

## 16. Interview Follow-Up Questions
- Dynamic pricing stability, ride-pooling route optimization, offline GPS buffering on tunnels.
