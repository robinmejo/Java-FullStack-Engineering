# HLD 12 — Ticket Booking (Flash Sale / Concert)

## 1. Architecture Diagram
![Ticket Booking (Flash Sale / Concert) Architecture](../assets/system-design/hld-12-ticket-booking.svg)

## 2. Functional Requirements
- Event browsing, seat selection, time-boxed holds, payment confirmation, QR ticket generation, zero overselling.

## 3. Non-Functional Requirements
- Survive 100× flash-sale spike cleanly; **absolute zero double-booked seats**.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- 1M users hitting 20k seats at 10:00 AM sharp → burst traffic demands admission control!

## 5. API Design
- `POST /api/v1/queue/join` · `POST /api/v1/shows/{id}/holds` · `POST /api/v1/bookings/confirm`

## 6. Data Modeling & Database Selection
- `show_seats(show_id, seat_id, status, version)`, `bookings(id, show_id, seat_id, user_id, status, UNIQUE(show_id, seat_id))`.

**Database choice:** PostgreSQL (unbreakable uniqueness source of truth!) + **Redis** (virtual waiting room + fast TTL holds + read-heavy seat map snapshot).

## 7. Components & Responsibilities
- **Virtual Waiting Room** (token-bucket admission queue), Seat Hold Service (Redis Lua `SET NX EX`), Booking DB Service, Payment Orchestrator, QR/Email Generator.

## 8. Data Flow (Read & Write Paths)
- Users enter Waiting Room → admitted gradually at DB-safe RPS → select seat → Redis atomic hold (`600s`) → pay → DB confirms inside tx verifying unique `(show_id, seat_id)` → issue signed QR.

## 9. Synchronous vs. Asynchronous Communication
- Hold/confirm sync; QR rendering, emails, and seat-map broadcast diffs async.

## 10. Caching Strategy
- Cache seat-map snapshots (1–2s TTL or event-pushed) so 100k browsers don't slam PostgreSQL!

## 11. Scaling Strategy
- CDN + Waiting Room absorbs 99% of excess spike **before** traffic ever touches backend/DB!

## 12. Security Boundaries
- Bot protection/rate limit, signed unforgeable QR payloads (HMAC/Ed25519 offline scan!), no seat hoarding (max N per user).

## 13. Failure Scenarios & Recovery
- Payment succeeds after hold expired → auto-refund immediately via Saga compensation + clear UX.

## 14. Bottlenecks
- DB row hotspot on single popular event (completely tamed by Waiting Room admission pacing + Redis hold layer!).

## 15. Trade-Offs
- Waiting Room adds small UX wait but guarantees 100% uptime instead of total site crash!

## 16. Interview Follow-Up Questions
- Dynamic tiered pricing, adjacent-seat allocation, resale/transfer fraud prevention.
