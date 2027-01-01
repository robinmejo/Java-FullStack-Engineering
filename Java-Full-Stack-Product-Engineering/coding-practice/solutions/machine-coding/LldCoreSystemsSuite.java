import java.math.BigDecimal;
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
