# HLD 13 — Distributed Rate Limiter

## 1. Architecture Diagram
![Distributed Rate Limiter Architecture](../assets/system-design/hld-13-distributed-rate-limiter.svg)

## 2. Functional Requirements
- Throttle requests across API gateways by user, IP, API key, or route tier; return `429` + standard `Retry-After` & `X-RateLimit-*` headers.

## 3. Non-Functional Requirements
- Overhead < 2–5ms p99; accurate enough globally; resilient if rate-limit store degrades.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- 100k+ RPS across dozens of gateway pods; tiny Redis memory per active key (~100 bytes).

## 5. API Design
- Internal middleware hook (or gRPC `ShouldAllow(key, cost)` returning `{ allowed, remaining, resetAt }`).

## 6. Data Modeling & Database Selection
- Redis keys: `rl:{tier}:{clientId}` (Hash for Token Bucket `{tokens, last_ts}`, or ZSET/counter pair for Sliding Window Counter).

**Database choice:** **Redis Cluster** executing **atomic Lua scripts** (eliminates read-modify-write race conditions across gateway pods!).

## 7. Components & Responsibilities
- Local L1 coarse guard (in gateway memory) + Distributed Redis Cluster (Lua scripts) + Dynamic Rule Config Service.

## 8. Data Flow (Read & Write Paths)
- Request hits Gateway → load matching tier rule → execute atomic Lua script on Redis (`refill + check + decrement` in 1 round-trip!) → allow or emit `429`.

## 9. Synchronous vs. Asynchronous Communication
- Strictly synchronous & ultra-fast on request path; violation analytics/logs strictly async.

## 10. Caching Strategy
- Rules cached locally in gateway pods (refreshed via pub/sub or short poll); Redis *is* the fast state store.

## 11. Scaling Strategy
- Shard Redis Cluster by `{clientId}` hash tag; for global multi-region APIs use **periodic async sync** or sticky edge quotas.

## 12. Security Boundaries
- Never trust spoofed `X-Forwarded-For` — read real client IP from trusted LB hop only!

## 13. Failure Scenarios & Recovery
- Redis unreachable → decide **fail-open** (availability for normal browsing) vs **fail-closed** (strict protection for `/auth/login` or `/payments`!).

## 14. Bottlenecks
- Single global hotspot key (e.g., anonymous NAT IP or huge enterprise API key) hitting one Redis shard.

## 15. Trade-Offs
- Exact sliding window log (`ZSET`, heavy RAM) vs. Sliding Window Counter / Token Bucket (`O(1)` RAM, near-exact!).

## 16. Interview Follow-Up Questions
- Per-endpoint cost weights (heavy search = 5 tokens), burst vs sustained quotas, gRPC streaming limits.
