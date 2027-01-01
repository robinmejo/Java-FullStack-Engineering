"""Write LLD 07-12, MC-01 problem, and LldCoreSystemsSuite.java with guaranteed exact paths."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering"

FILES = {
    "11-LLD/07-notification-system/README.md": """# LLD 07 — Notification System

1. **Requirements:** Multi-channel delivery (`EMAIL`, `SMS`, `PUSH`); templated payloads; user channel preferences & opt-out; per-user rate capping; retries with exponential backoff; dead-letter queue for permanent failures.
2. **Assumptions:** Async worker pool handles delivery; critical OTP/transactional alerts bypass promo opt-outs.
3. **Entities & Responsibilities:** `NotificationService`, `NotificationChannel` interface, `EmailChannel`/`SmsChannel`/`PushChannel`, `TemplateRenderer`, `RetryPolicy`, `PreferenceRepository`.
4. **Relationships:** `NotificationService` checks preferences → renders template → dispatches via `Map<Channel, NotificationChannel>` wrapped in `RetryPolicy`.
5. **Pattern Selection:** **Strategy** (`NotificationChannel`), **Adapter** (SES/Twilio/FCM SDKs), **Decorator** (retry, metrics, rate-limit wrappers around channels).
6. **UML Class Diagram:**
   ![Notification System UML](../../assets/lld/07-notification-system-uml.svg)
7. **Core Java Sketch:** Inject `List<NotificationChannel>` → map by `channelType()` → execute outside caller DB transaction with idempotency key (`notificationId`) to prevent duplicate SMS spam.
8. **Execution Flow:** Validate request → check dedupe key → check prefs/quiet hours → render template (**HTML-escape user variables for Email XSS safety!**) → dispatch with timeout & retry → log delivery status.
9. **Testing:** Opted-out user skipped for `PROMO` yet receives `OTP`; transient `503` retries & succeeds; permanent `400 invalid phone` skips retry and goes straight to DLT.
10. **Concurrency:** Separate executor/bulkhead queues per priority (`OTP` never starved behind 500k marketing emails!).
11. **Trade-Offs:** Sync dispatch is simple for <5 RPS; high throughput requires Kafka priority topics.
12. **Interview Discussion & Follow-Ups:** Provider failover (Twilio down → fallback to SNS), batch digests, tracking opens/bounces via webhooks.
""",
    "11-LLD/08-payment-system/README.md": """# LLD 08 — Payment System

1. **Requirements:** Initiate charge, authorize/capture, partial/full refund; **strict idempotency** preventing double-charging on retries; immutable double-entry ledger; pluggable payment gateways (Stripe/Razorpay/UPI).
2. **Assumptions:** Amount stored in **minor currency units (`long cents/paise`)** + ISO-4217 currency code.
3. **Entities & Responsibilities:** `PaymentService`, `Payment` (`INITIATED → AUTHORIZED → CAPTURED / FAILED / REFUNDED`), `IdempotencyStore`, `PaymentGateway` port, `LedgerRecorder`.
4. **Relationships:** `PaymentService` locks `IdempotencyStore` → calls `PaymentGateway` → transitions `Payment` → appends balanced debit/credit rows to `LedgerRecorder`.
5. **Pattern Selection:** **Adapter** (`PaymentGateway`), **State** (`PaymentState`), **Command** (audit/replayable intent).
6. **UML Class Diagram:**
   ![Payment System UML](../../assets/lld/08-payment-system-uml.svg)
7. **Critical Double-Entry Invariant:** Every movement records balanced entries (`SUM(debits) == SUM(credits)`): e.g., Customer Wallet `-1000`, Merchant Escrow `+970`, Platform Fee `+30`. **Never `UPDATE` a ledger row — append a reversal row!**
8. **Execution Flow:** Check `idempotencyKey` (same key + different payload hash → reject `422`!) → persist `INITIATED` → call external PSP *outside DB tx* with timeout → reconcile/update state → append ledger entries → publish outbox event.
9. **Testing:** Replayed identical `Idempotency-Key` returns cached response with **1 gateway call**; mismatched payload rejected; gateway timeout leaves `PENDING` for reconciliation job.
10. **Concurrency:** DB unique constraint on `idempotency_key` beats in-memory `Map` checks across multi-pod deployments.
11. **Trade-Offs:** Strong consistency adds slight latency vs. zero tolerance for duplicate/lost money.
12. **Interview Discussion & Follow-Ups:** Webhook signature verification (HMAC + replay window), chargebacks, daily PSP settlement reconciliation.
""",
    "11-LLD/09-rate-limiter/README.md": """# LLD 09 — Rate Limiter

1. **Requirements:** Allow/deny requests per client key (userId, IP, API key); support interchangeable algorithms (**Token Bucket**, **Sliding Window Counter**, **Fixed Window**); thread-safe; testable without `Thread.sleep()`.
2. **Assumptions:** Single-JVM in-memory design first; injectable `Clock` interface for instant deterministic unit tests.
3. **Entities & Responsibilities:** `RateLimiter` interface (`allow(String key)`), `TokenBucketLimiter`, `SlidingWindowCounterLimiter`, `Clock`, `RateLimitFilter`.
4. **Relationships:** `RateLimitFilter` depends solely on `RateLimiter`; limiters depend on `Clock`.
5. **Pattern Selection:** **Strategy** (`RateLimiter` algorithms), **Dependency Inversion** (`Clock`).
6. **UML Class Diagram:**
   ![Rate Limiter UML](../../assets/lld/09-rate-limiter-uml.svg)
7. **Algorithms Compared:** Token Bucket (burst-friendly API standard), Leaky Bucket (smooth outflow), Fixed Window (2× boundary burst bug), Sliding Window Counter (`O(1)` memory, smooth boundary).
8. **Execution Flow:** Refill tokens elapsed since `lastRefillMs` capped at `capacity` → if `tokens >= 1.0`, decrement & return `true`, else `false` (`429 Too Many Requests` + `Retry-After`).
9. **Testing:** Burst up to capacity succeeds, next call fails; advance fake `Clock` by exact refill interval → next call succeeds. *(Verified in `LldCoreSystemsSuite.java`!)*
10. **Concurrency:** Lock **per-bucket** (`synchronized (bucket)`), never globally across all clients!
11. **Trade-Offs:** Stale inactive client keys must be evicted (TTL/LRU) or the map leaks memory!
12. **Interview Discussion & Follow-Ups:** Multi-node scaling → **Redis + Lua atomic script** (see HLD 13!). Fail-open vs. fail-closed if Redis goes down.
""",
    "11-LLD/10-logging-framework/README.md": """# LLD 10 — Logging Framework

1. **Requirements:** Levels (`DEBUG < INFO < WARN < ERROR`); threshold filtering; pluggable formatters (`PlainText`, `JsonFormatter`); pluggable appenders (`Console`, `RotatingFile`, `AsyncQueue`); zero blocking of business threads when I/O slows.
2. **Assumptions:** Thread-safe logger registry; lazy message supplier avoids string concatenation cost when level is disabled.
3. **Entities & Responsibilities:** `Logger`, `LogLevel`, `LogEvent` (immutable record), `LogFormatter`, `LogAppender`, `AsyncAppender` (bounded queue + background worker).
4. **Relationships:** `Logger` filters by level → builds `LogEvent` → fans out to `List<LogAppender>` → each formats via `LogFormatter`.
5. **Pattern Selection:** **Chain of Responsibility** (level filter/routing), **Strategy** (`LogFormatter`, `LogAppender`), **Observer** (fan-out to appenders).
6. **UML Class Diagram:**
   ![Logging Framework UML](../../assets/lld/10-logging-framework-uml.svg)
7. **Core Java Sketch:** Bounded `ArrayBlockingQueue` inside `AsyncAppender` drops/counts low-priority `DEBUG` logs under disk saturation instead of stalling HTTP threads or causing OOM!
8. **Execution Flow:** Check `level.ordinal() >= configured.ordinal()` *before* evaluating supplier/formatting → capture timestamp, thread, logger name, MDC traceId → enqueue/write.
9. **Testing:** Filtered `DEBUG` message never invokes supplier lambda; JSON formatter escapes quotes/newlines safely (prevents CRLF log-injection!).
10. **Concurrency:** Lock-free level read (`volatile LogLevel`), thread-safe appender writes, graceful flush on JVM shutdown hook.
11. **Trade-Offs:** Async logging boosts throughput at slight risk of losing last few buffered events during hard `SIGKILL` crash.
12. **Interview Discussion & Follow-Ups:** Log rotation by size/time, PII redaction filter, structured key-value fields (`SLF4J`/`Logback`/`Log4j2` Disruptor).
""",
    "11-LLD/11-cab-booking/README.md": """# LLD 11 — Cab Booking (Uber Core)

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
""",
    "11-LLD/12-inventory-management/README.md": """# LLD 12 — Inventory Management System

1. **Requirements:** Track SKU stock across multiple warehouses using **`available`** and **`reserved`** counts; reserve on checkout (with TTL expiry); commit on payment success; release on cancel/expiry; zero overselling under flash sales; complete movement audit log.
2. **Assumptions:** Quantities always positive integers; invariant `available >= 0 && reserved >= 0`.
3. **Entities & Responsibilities:** `InventoryService`, `WarehouseStock` (`sku`, `warehouseId`, `available`, `reserved`, `version`), `Reservation` (`HELD`, `COMMITTED`, `RELEASED`, `EXPIRED`), `AllocationPolicy`, `StockMovementLog`.
4. **Relationships:** `InventoryService` picks warehouse via `AllocationPolicy`, updates `WarehouseStock` atomically, records `Reservation` & `StockMovementLog`.
5. **Pattern Selection:** **Strategy** (`AllocationPolicy`), **State** (`ReservationState`).
6. **UML Class Diagram:**
   ![Inventory Management UML](../../assets/lld/12-inventory-management-uml.svg)
7. **Database-Level Production Guard (Zero Overselling!):**
```sql
UPDATE warehouse_stock
SET available = available - :qty,
    reserved  = reserved  + :qty,
    version   = version   + 1
WHERE sku = :sku
  AND warehouse_id = :wh
  AND available >= :qty;
```
8. **Execution Flow:** Check `idempotencyKey` → atomically reserve → create TTL reservation → on payment commit (`reserved -= qty`) or release (`reserved -= qty, available += qty`) → append immutable `StockMovementLog`.
9. **Testing:** 50 concurrent threads reserving 1 unit with `available = 5` → **strictly 5 succeed, 45 fail**; double-release blocked!
10. **Concurrency:** Atomic conditional SQL `UPDATE` (hot SKU) or sorted per-`(sku, warehouseId)` locks in memory.
11. **Trade-Offs:** Reserving on *add-to-cart* enables hoarding DoS — reserve at **checkout start** with short TTL (5–15 min)!
12. **Interview Discussion & Follow-Ups:** Split-shipment across 2 warehouses, damaged/returned stock quarantine, backorders, restock sync.
""",
    "coding-practice/machine-coding/01-rate-limiter-and-parking-lot.md": """# Machine Coding Problem MC-01: Thread-Safe Token Bucket Rate Limiter & Parking Lot Core

- **Difficulty:** SDE-2 Machine Coding (60–90 min combined)
- **Concepts Tested:** Strategy pattern, per-key locking, injectable `Clock` (no flaky `sleep()` tests!), clean OOP invariants, concurrency testing
- **Prerequisites:** [LLD 01 — Parking Lot](../../11-LLD/01-parking-lot/README.md) & [LLD 09 — Rate Limiter](../../11-LLD/09-rate-limiter/README.md)

## Prompt
Implement cleanly without frameworks:
1. **`TokenBucketLimiter`:** Per-client burst `capacity` and steady `refillPerSecond`, using an injectable `Clock` interface so tests run in < 1ms without `Thread.sleep()`.
2. **`ParkingLot`:** Concurrent `park()` / `unpark()` across `BIKE`/`CAR` spots with ceiling-hour pricing and double-unpark protection.
3. **`DebtSimplifier` (Splitwise bonus):** Given net integer balances, produce greedy minimal settlements.

## Hints
- Lock **per bucket / per spot**, never globally.
- Always guard invariants in constructors.
- Verify Splitwise net balances sum cleanly to `0`.

---
> When done attempting independently: [Executable Reference Suite](../solutions/machine-coding/LldCoreSystemsSuite.java)
""",
    "coding-practice/solutions/machine-coding/LldCoreSystemsSuite.java": """import java.math.BigDecimal;
import java.time.Duration;
import java.time.Instant;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.PriorityQueue;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.locks.ReentrantLock;

public class LldCoreSystemsSuite {

    interface Clock { long nowMillis(); }

    static final class FakeClock implements Clock {
        long ms;
        FakeClock(long startMs) { this.ms = startMs; }
        void advance(long deltaMs) { this.ms += deltaMs; }
        @Override public long nowMillis() { return ms; }
    }

    static final class TokenBucketLimiter {
        private static final class Bucket {
            double tokens;
            long lastRefillMs;
            Bucket(double tokens, long nowMs) { this.tokens = tokens; this.lastRefillMs = nowMs; }
        }
        private final double capacity;
        private final double refillPerMs;
        private final Clock clock;
        private final ConcurrentHashMap<String, Bucket> buckets = new ConcurrentHashMap<>();

        TokenBucketLimiter(double capacity, double refillPerSec, Clock clock) {
            this.capacity = capacity;
            this.refillPerMs = refillPerSec / 1000.0;
            this.clock = clock;
        }

        boolean allow(String clientId) {
            long now = clock.nowMillis();
            Bucket b = buckets.computeIfAbsent(clientId, k -> new Bucket(capacity, now));
            synchronized (b) {
                long elapsed = Math.max(0, now - b.lastRefillMs);
                b.tokens = Math.min(capacity, b.tokens + elapsed * refillPerMs);
                b.lastRefillMs = now;
                if (b.tokens >= 1.0) {
                    b.tokens -= 1.0;
                    return true;
                }
                return false;
            }
        }
    }

    enum VehicleType { BIKE, CAR }
    record Vehicle(String plate, VehicleType type) {}
    record Ticket(String id, String spotId, VehicleType type, Instant entry) {}

    static final class Spot {
        final String id;
        final VehicleType type;
        final ReentrantLock lock = new ReentrantLock();
        Vehicle parked;
        Spot(String id, VehicleType type) { this.id = id; this.type = type; }
        boolean tryPark(Vehicle v) {
            if (v.type() != type) return false;
            lock.lock();
            try {
                if (parked != null) return false;
                parked = v;
                return true;
            } finally { lock.unlock(); }
        }
        void leave() {
            lock.lock();
            try { parked = null; } finally { lock.unlock(); }
        }
    }

    static final class ParkingLot {
        private final List<Spot> spots;
        private final Map<String, Spot> byId = new ConcurrentHashMap<>();
        private final Map<String, Ticket> active = new ConcurrentHashMap<>();

        ParkingLot(List<Spot> spots) {
            this.spots = List.copyOf(spots);
            spots.forEach(s -> byId.put(s.id, s));
        }

        Ticket park(Vehicle v, Instant now) {
            for (Spot s : spots) {
                if (s.tryPark(v)) {
                    Ticket t = new Ticket(UUID.randomUUID().toString(), s.id, v.type(), now);
                    active.put(t.id(), t);
                    return t;
                }
            }
            return null;
        }

        BigDecimal unpark(String ticketId, Instant now) {
            Ticket t = active.remove(ticketId);
            if (t == null) throw new IllegalArgumentException("Invalid/already closed ticket");
            byId.get(t.spotId()).leave();
            long mins = Math.max(1, Duration.between(t.entry(), now).toMinutes());
            long hours = (mins + 59) / 60;
            return (t.type() == VehicleType.CAR ? new BigDecimal("50") : new BigDecimal("20"))
                    .multiply(BigDecimal.valueOf(hours));
        }
    }

    record Transfer(String from, String to, long cents) {}

    static List<Transfer> simplifyDebts(Map<String, Long> netBalances) {
        record Entry(String user, long amount) {}
        PriorityQueue<Entry> creditors = new PriorityQueue<>(Comparator.comparingLong(Entry::amount).reversed());
        PriorityQueue<Entry> debtors = new PriorityQueue<>(Comparator.comparingLong(Entry::amount).reversed());
        netBalances.forEach((u, bal) -> {
            if (bal > 0) creditors.offer(new Entry(u, bal));
            else if (bal < 0) debtors.offer(new Entry(u, -bal));
        });
        List<Transfer> txns = new ArrayList<>();
        while (!creditors.isEmpty() && !debtors.isEmpty()) {
            Entry c = creditors.poll();
            Entry d = debtors.poll();
            long settle = Math.min(c.amount(), d.amount());
            txns.add(new Transfer(d.user(), c.user(), settle));
            if (c.amount() > settle) creditors.offer(new Entry(c.user(), c.amount() - settle));
            if (d.amount() > settle) debtors.offer(new Entry(d.user(), d.amount() - settle));
        }
        return txns;
    }

    public static void main(String[] args) throws InterruptedException {
        FakeClock clock = new FakeClock(0);
        TokenBucketLimiter limiter = new TokenBucketLimiter(2, 1.0, clock);
        if (!limiter.allow("u1") || !limiter.allow("u1") || limiter.allow("u1")) throw new AssertionError("RL burst");
        clock.advance(1000);
        if (!limiter.allow("u1") || limiter.allow("u1")) throw new AssertionError("RL refill");
        if (!limiter.allow("u2")) throw new AssertionError("RL per-user isolation");

        List<Spot> spots = new ArrayList<>();
        for (int i = 0; i < 5; i++) spots.add(new Spot("C" + i, VehicleType.CAR));
        ParkingLot lot = new ParkingLot(spots);
        AtomicInteger parkedCount = new AtomicInteger();
        CountDownLatch done = new CountDownLatch(20);
        Instant t0 = Instant.parse("2027-01-01T10:00:00Z");
        try (ExecutorService exec = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 20; i++) {
                final String plate = "KA01-" + i;
                exec.submit(() -> {
                    try {
                        if (lot.park(new Vehicle(plate, VehicleType.CAR), t0) != null) parkedCount.incrementAndGet();
                    } finally { done.countDown(); }
                });
            }
        }
        if (!done.await(5, TimeUnit.SECONDS)) throw new AssertionError("Parking timeout");
        if (parkedCount.get() != 5) throw new AssertionError("Expected 5 parked, got " + parkedCount.get());

        ParkingLot single = new ParkingLot(List.of(new Spot("C1", VehicleType.CAR)));
        Ticket tk = single.park(new Vehicle("TEST", VehicleType.CAR), t0);
        BigDecimal fee = single.unpark(tk.id(), t0.plus(Duration.ofMinutes(61)));
        if (!new BigDecimal("100").equals(fee)) throw new AssertionError("Fee ceiling failed: " + fee);

        List<Transfer> settled = simplifyDebts(Map.of("A", 1000L, "B", -600L, "C", -400L));
        long sum = settled.stream().mapToLong(Transfer::cents).sum();
        if (settled.size() != 2 || sum != 1000L) throw new AssertionError("Splitwise failed: " + settled);

        System.out.println("LldCoreSystemsSuite (RateLimiter + ConcurrentParkingLot + Splitwise): ALL TESTS PASSED");
    }
}
""",
}

for rel, content in FILES.items():
    p = REPO / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
print(f"Wrote {len(FILES)} files cleanly to {REPO}")
