# HLD 05 — Netflix (VOD Streaming & Control Plane)

## 1. Architecture Diagram
![Netflix (VOD Streaming & Control Plane) Architecture](../assets/system-design/hld-05-netflix.svg)

## 2. Functional Requirements
- Browse personalized catalog, continue watching, multi-profile playback, DRM license exchange, adaptive streaming.

## 3. Non-Functional Requirements
- Control plane 99.99% availability with graceful degradation (never fail homepage if recommendations die!).

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Mostly read-heavy browsing + massive ISP-local egress handled off-cloud by Open Connect Appliances (OCAs).

## 5. API Design
- `GET /api/v1/browse` · `POST /api/v1/playback/license` · `PUT /api/v1/progress/{titleId}`

## 6. Data Modeling & Database Selection
- `profiles`, `titles`, `viewing_progress(profile_id, title_id, position_sec, updated_at)`.

**Database choice:** Cassandra/CockroachDB (viewing history across regions) + EVCache/Redis (profiles/recs) + Open Connect CDN (media).

## 7. Components & Responsibilities
- **Control Plane** (API Edge, Playback/DRM, Catalog, Recs, Fallback cache) vs. **Data Plane** (ISP-embedded OCA servers serving video bytes).

## 8. Data Flow (Read & Write Paths)
- Player asks Control Plane for nearest healthy OCA URLs + DRM license → streams directly from ISP-local OCA!

## 9. Synchronous vs. Asynchronous Communication
- Playback auth sync; viewing progress heartbeats & ML feature pipelines async via Kafka.

## 10. Caching Strategy
- Aggressive pre-warming of new releases onto OCAs off-peak overnight before launch morning!

## 11. Scaling Strategy
- Multi-region active-active Control Plane for instant regional failover.

## 12. Security Boundaries
- Per-stream DRM license, concurrent device limit, geo-licensing enforcement, mTLS internally.

## 13. Failure Scenarios & Recovery
- Recommendation service down → circuit breaker serves **precomputed generic popular titles fallback**!

## 14. Bottlenecks
- Cross-region failover replication consistency; cold popular launch traffic spikes.

## 15. Trade-Offs
- Precomputing homepage shelves offline reduces p95 latency at the cost of real-time personalization freshness.

## 16. Interview Follow-Up Questions
- Chaos engineering (Chaos Monkey / FiT), A/B testing framework, subtitle localization.
