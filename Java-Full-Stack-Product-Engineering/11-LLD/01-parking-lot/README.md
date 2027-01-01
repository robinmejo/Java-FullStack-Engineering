# LLD 01 — Parking Lot

1. **Requirements:** Multi-floor lot; vehicle types (`BIKE`, `CAR`, `TRUCK`); spot compatibility (`COMPACT`, `LARGE`, `EV`); issue ticket on entry; compute fee on exit; prevent double-assigning same spot.
2. **Assumptions:** Single lot instance in memory; hourly rounding-up pricing; payment recorded synchronously via port.
3. **Entities & Responsibilities:** `ParkingLot` (orchestrator, active tickets), `ParkingFloor` (manages spots), `ParkingSpot` (atomic occupy/release), `Vehicle` (plate + type), `Ticket` (immutable record), `PricingStrategy` (fee calculation).
4. **Relationships:** `ParkingLot` owns `1..* ParkingFloor` → `1..* ParkingSpot`; issues `Ticket`; delegates pricing to `PricingStrategy`.
5. **Pattern Selection:** **Strategy** (`PricingStrategy` — hourly, flat, weekend, surge), **Factory** (spot/vehicle creation), **Composition**.
6. **UML Class Diagram:**
   ![Parking Lot UML](../../assets/lld/01-parking-lot-uml.svg)
7. **Core Java Implementation:**
```java
import java.math.BigDecimal;
import java.time.Duration;
import java.time.Instant;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.locks.ReentrantLock;

public final class ParkingLotDesign {
    public enum VehicleType { BIKE, CAR, TRUCK }
    public record Vehicle(String plate, VehicleType type) {}
    public record Ticket(String ticketId, String plate, String spotId, VehicleType type, Instant entryTime) {}
    public record Receipt(String ticketId, BigDecimal fee, Duration duration) {}

    public interface PricingStrategy {
        BigDecimal calculateFee(Ticket ticket, Instant exitTime);
    }

    public static final class HourlyPricing implements PricingStrategy {
        private final Map<VehicleType, BigDecimal> rates = Map.of(
                VehicleType.BIKE, new BigDecimal("20"),
                VehicleType.CAR, new BigDecimal("50"),
                VehicleType.TRUCK, new BigDecimal("100"));

        @Override
        public BigDecimal calculateFee(Ticket ticket, Instant exitTime) {
            long minutes = Math.max(1, Duration.between(ticket.entryTime(), exitTime).toMinutes());
            long hours = (minutes + 59) / 60; // ceiling hours
            return rates.get(ticket.type()).multiply(BigDecimal.valueOf(hours));
        }
    }

    public static final class ParkingSpot {
        private final String id;
        private final VehicleType supported;
        private Vehicle current;
        private final ReentrantLock lock = new ReentrantLock();

        public ParkingSpot(String id, VehicleType supported) {
            this.id = id;
            this.supported = supported;
        }
        public boolean tryAssign(Vehicle v) {
            if (v.type() != supported) return false;
            lock.lock();
            try {
                if (current != null) return false;
                current = v;
                return true;
            } finally { lock.unlock(); }
        }
        public void release() {
            lock.lock();
            try { current = null; } finally { lock.unlock(); }
        }
        public String id() { return id; }
    }

    private final List<ParkingSpot> spots;
    private final Map<String, ParkingSpot> spotById = new ConcurrentHashMap<>();
    private final Map<String, Ticket> activeTickets = new ConcurrentHashMap<>();
    private final PricingStrategy pricing;

    public ParkingLotDesign(List<ParkingSpot> spots, PricingStrategy pricing) {
        this.spots = List.copyOf(spots);
        this.pricing = pricing;
        spots.forEach(s -> spotById.put(s.id(), s));
    }

    public Ticket park(Vehicle v, Instant now) {
        for (ParkingSpot spot : spots) {
            if (spot.tryAssign(v)) {
                Ticket t = new Ticket(UUID.randomUUID().toString(), v.plate(), spot.id(), v.type(), now);
                activeTickets.put(t.ticketId(), t);
                return t;
            }
        }
        throw new IllegalStateException("No spot available for " + v.type());
    }

    public Receipt unpark(String ticketId, Instant now) {
        Ticket t = activeTickets.remove(ticketId);
        if (t == null) throw new IllegalArgumentException("Unknown ticket: " + ticketId);
        spotById.get(t.spotId()).release();
        return new Receipt(ticketId, pricing.calculateFee(t, now), Duration.between(t.entryTime(), now));
    }
}
```
8. **Execution Flow:** `park()` scans spots → atomically claims first matching free spot via per-spot lock → stores ticket; `unpark()` atomically removes ticket (`ConcurrentHashMap.remove` prevents double-exit!) → releases spot → calculates fee.
9. **Testing:** Verify normal park/unpark, lot-full error, double-unpark rejection, ceiling-hour boundary (61 min → 2 hours!), concurrent 20 threads competing for 5 spots.
10. **Concurrency:** Per-spot `ReentrantLock` allows multiple entry gates to allocate *different* spots concurrently without locking the entire lot!
11. **Trade-Offs:** Linear scan over spots is fine for small lots; for 10,000 spots, maintain per-type free queues (`ConcurrentLinkedQueue`) or nearest-gate `PriorityQueue` (`O(log n)`).
12. **Interview Discussion & Follow-Ups:** EV charging add-ons (Decorator/capability tags), multi-vehicle-size fallback (`BIKE` in `CAR` spot?), pre-reserved slots, DB persistence (`SELECT ... FOR UPDATE SKIP LOCKED`).
