# LLD 11 — Cab Booking (Uber Core)

1. **Requirements:** Register riders/drivers; drivers toggle availability & update GPS location; rider requests ride → match nearest available driver atomically → fare estimate (distance + surge) → trip lifecycle (`REQUESTED → ASSIGNED → STARTED → COMPLETED / CANCELLED`).
2. **Assumptions:** Haversine/Euclidean distance; single active trip per rider and per driver.
3. **Entities & Responsibilities:** `RideService`, `Rider`, `Driver` (`AtomicBoolean available`), `Trip` (state machine), `MatchStrategy` (`NearestDriver`), `FareStrategy` (`BasePlusDistanceSurge`).
4. **Relationships:** `RideService` creates `Trip`, delegates search to `MatchStrategy`, fare to `FareStrategy`, reserves `Driver`.
5. **Pattern Selection:** **Strategy** (`MatchStrategy`, `FareStrategy`), **State** (`TripState`), **Observer** (trip updates).
6. **UML Class Diagram:**
   ![Cab Booking UML](../../assets/lld/11-cab-booking-uml.svg)
7. **Concurrency Guard:** `driver.tryReserve()` uses `available.compareAndSet(true, false)` so two concurrent ride requests never grab the same driver!
8. **Execution Flow:** Validate rider has no active trip → estimate fare → match & atomically reserve driver → start → end trip → finalize fare & release driver.
9. **Testing:** 10 riders racing for 1 driver → strictly 1 succeeds; surge pricing boundary; illegal transition (`REQUESTED → COMPLETED`) rejected.
10. **Trade-Offs:** Linear driver scan works in small demos; scale to Redis Geo / H3 hex grids (HLD 06!).
11. **Interview Discussion & Follow-Ups:** Driver declines within 15s (timeout + re-match next driver), cancellation fee, scheduled rides, ride-pooling.
