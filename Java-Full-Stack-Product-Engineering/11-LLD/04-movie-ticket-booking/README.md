# LLD 04 — Movie Ticket Booking (BookMyShow Core)

1. **Requirements:** Browse movies/theaters/shows; view seat availability; **hold selected seats temporarily (e.g., 10 min)** while paying; confirm booking on payment success; release seats automatically on expiry or failure; **zero double bookings under flash traffic!**
2. **Assumptions:** Single show seat map; payment gateway simulated behind `PaymentPort`.
3. **Entities & Responsibilities:** `Show`, `ShowSeat` (`AVAILABLE`, `HELD`, `BOOKED`), `SeatLockManager` (atomic TTL holds), `Booking` (`PENDING`, `CONFIRMED`, `EXPIRED`, `CANCELLED`), `BookingService`.
4. **Relationships:** `Show 1 → * ShowSeat`; `Booking → * ShowSeat`; `BookingService` coordinates `SeatLockManager` + `PaymentPort`.
5. **Pattern Selection:** **State** (`BookingState`), **Adapter** (`PaymentPort`), **Strategy** (pricing by seat tier / surge).
6. **UML Class Diagram:**
   ![Movie Ticket Booking UML](../../assets/lld/04-movie-booking-uml.svg)
7. **Core Locking Logic (Prevents Double Booking & Deadlocks!):**
```java
// Sort seatIds BEFORE locking to prevent circular-wait deadlocks when
// User A picks [S1, S2] and User B picks [S2, S1]!
List<String> sortedSeats = seatIds.stream().distinct().sorted().toList();
```
8. **Execution Flow:** Sort seat IDs → atomically verify none are `BOOKED` or validly `HELD` → create TTL lock (`expiresAt = now + 10m`) → charge payment with `Idempotency-Key` → verify lock still owned by this `bookingId` → commit `CONFIRMED` + `BOOKED`!
9. **Testing:** Two threads grabbing overlapping seats `[A1, A2]` vs `[A2, A3]` → exactly 1 succeeds; expired lock reclaimed by next buyer; payment failure releases hold immediately.
10. **Concurrency (Critical!):** In production, use **Redis `SET key bookingId NX PX 600000`** for fast hold UX **AND** a **PostgreSQL `UNIQUE(show_id, seat_id)` constraint** on confirmed bookings as the unbreakable source of truth!
11. **Trade-Offs:** Holding locks in memory doesn't survive multi-instance scaling — Redis + DB unique constraint solves both speed and correctness.
12. **Interview Follow-Ups:** Late payment webhook arriving 5s *after* lock expired (auto-refund + notify!), group-adjacent seat suggestions, dynamic pricing.
