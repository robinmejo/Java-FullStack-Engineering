# High-Level Design and System Design

## Learning Objectives

- State requirements and estimate capacity.
- Design APIs and data models.
- Choose databases and communication.
- Scale, cache, partition, and fail safely.
- Explain bottlenecks and tradeoffs.

## Standard Answer Structure

1. Clarify functional and non-functional requirements.
2. Estimate traffic and storage.
3. Design APIs.
4. Model data.
5. Select storage.
6. Draw a high-level architecture.
7. Explain request flow.
8. Add caching and partitions.
9. Add resilience and observability.
10. Identify bottlenecks and alternatives.

## Core Concepts

| Concept | Key question |
|---|---|
| Availability | What can fail and must remain usable? |
| Consistency | Which observations must agree? |
| Latency | Which operations meet time targets? |
| Throughput | How much work can the system sustain? |
| Partition tolerance | How can it operate during network partitions? |
| Backpressure | How can overload be stopped or degraded? |

## Architecture Example

For a URL shortener:

- API gateway handles limits and TLS.
- Write service validates long URL and generates or accepts a key.
- Data store stores key, URL, owner, and expiry.
- Read path checks cache, then datastore.
- Analytics can consume events asynchronously.

## Implementation Slice: Process-Local Token Bucket

```java
final class TokenBucket {
    private final long capacity;
    private final double tokensPerNano;
    private double tokens;
    private long lastRefillNanos;

    TokenBucket(long capacity, double tokensPerSecond) {
        if (capacity <= 0 || tokensPerSecond <= 0) {
            throw new IllegalArgumentException("limits must be positive");
        }
        this.capacity = capacity;
        this.tokensPerNano = tokensPerSecond / 1_000_000_000.0;
        this.tokens = capacity;
        this.lastRefillNanos = System.nanoTime();
    }

    synchronized boolean tryAcquire(long amount) {
        if (amount <= 0 || amount > capacity) return false;
        long now = System.nanoTime();
        long elapsed = now - lastRefillNanos;
        tokens = Math.min(capacity, tokens + elapsed * tokensPerNano);
        lastRefillNanos = now;
        if (tokens < amount) return false;
        tokens -= amount;
        return true;
    }
}
```

The bucket starts full, refills at a fixed rate up to capacity, and atomically subtracts tokens while holding the monitor. This is process-local: instances have independent limits, and restart resets state. A distributed limiter needs a shared atomic operation (for example, a Redis script) and a clear policy for Redis failure.

## API and Data Sketch

For a rate-limited API, define the identity key before choosing storage:

```text
limitKey = (tenantId, routeId, timeWindow)
decision = allow | reject
rejection response = 429 + Retry-After when known
```

An IP-only key may penalize users behind NAT; an untrusted caller-supplied tenant ID is not an authorization identity. State the maximum key cardinality and expiry behavior to bound storage.

## Capacity Estimation

Use explicit assumptions:

```text
100 million writes/month
~38 writes/second average
peak 3x average = ~114 writes/second
read:write 100:1
~11,400 reads/second average peak
```

Do not present numbers as facts; state assumptions and rounding.

## System Design Problems

- URL shortener
- Chat
- Notification service
- Payment system
- E-commerce
- Ticket booking
- Distributed rate limiter
- Search autocomplete
- File storage
- Logging platform
