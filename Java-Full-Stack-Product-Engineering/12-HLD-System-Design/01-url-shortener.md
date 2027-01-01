# HLD 01 — URL Shortener (Bitly / TinyURL)

## 1. Architecture Diagram
![URL Shortener (Bitly / TinyURL) Architecture](../assets/system-design/hld-01-url-shortener.svg)

## 2. Functional Requirements
- Create short alias for long URL (optional custom alias & expiry TTL).
- Redirect short code to original URL.
- Track aggregate click analytics.

## 3. Non-Functional Requirements
- Read-heavy (~100:1 read/write).
- Redirect p95 < 20ms globally; high availability (99.99%).
- Short code length 7 chars Base62 (`62^7 ≈ 3.5T` unique URLs!).

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- 100M new URLs/mo ≈ ~40 writes/sec; 10B redirects/mo ≈ ~4,000 reads/sec (peak ~12k RPS).
- ~500 bytes/row → ~600 GB/year (easily fits sharded PG/NoSQL + hot Redis subset).

## 5. API Design
- `POST /api/v1/urls` `{ longUrl, customAlias?, expiresAt? }` → `201 { shortUrl, code }`
- `GET /{code}` → `302 Found` (tracks analytics) or `301 Moved Permanently` (browser caches — lower server load, less analytics!)

## 6. Data Modeling & Database Selection
- `urls(code VARCHAR(10) PK, long_url TEXT NOT NULL, user_id BIGINT, expires_at TIMESTAMPTZ, created_at TIMESTAMPTZ)`

**Database choice:** PostgreSQL (sharded by `code` hash) or DynamoDB/Cassandra (simple key-value lookup, zero joins needed!).

## 7. Components & Responsibilities
- API Gateway (rate limit, abuse block), Shorten/Redirect Service, **Key Generation Service (KGS)** allocating non-overlapping integer ranges to each pod, Redis cache, Kafka click events.

## 8. Data Flow (Read & Write Paths)
- **Write:** validate URL → grab next unused ID from pod range → Base62 encode → persist → return `201`.
- **Read:** Redis hit → `302` + async Kafka click event; miss → DB → populate Redis (with jittered TTL) → `302`.

## 9. Synchronous vs. Asynchronous Communication
- Redirect path strictly synchronous & lean; analytics click logging strictly async via Kafka!

## 10. Caching Strategy
- Cache-aside Redis holding top 20% hot links (~80% of traffic); negative-cache unknown codes (short TTL) to stop penetration attacks.

## 11. Scaling Strategy
- Stateless redirect pods auto-scale behind LB; pre-allocated ID ranges eliminate central DB counter contention; shard DB by hash(code).

## 12. Security Boundaries
- Reject `javascript:`/`file:` URLs (XSS/SSRF); scan against malware/phishing lists; rate-limit anonymous creation; non-sequential IDs prevent scraping!

## 13. Failure Scenarios & Recovery
- Redis down → rate-limit + fallback to read replicas; KGS down → pods keep serving from pre-fetched local ID block.

## 14. Bottlenecks
- Hot celebrity link hitting single Redis shard (fix: replicate hot keys or L1 in-pod cache!).

## 15. Trade-Offs
- `301` saves server load but sacrifices accurate click tracking; `302` enables analytics & instant retargeting.

## 16. Interview Follow-Up Questions
- Custom alias collisions (`UNIQUE` constraint + reserved-word list), expiry cleanup jobs, link preview metadata, geo-routing.
