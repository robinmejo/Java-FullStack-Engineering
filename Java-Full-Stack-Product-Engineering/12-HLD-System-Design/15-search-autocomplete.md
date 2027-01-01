# HLD 15 — Search Autocomplete (Typeahead)

## 1. Architecture Diagram
![Search Autocomplete (Typeahead) Architecture](../assets/system-design/hld-15-search-autocomplete.svg)

## 2. Functional Requirements
- Return top 5–10 relevant query suggestions as user types in `< 50–100ms`.

## 3. Non-Functional Requirements
- Ultra-low read latency; tolerate slightly stale popularity rankings (minutes–hours); high read RPS.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Keystroke RPS is huge (~3–5× actual searches!) even after 150ms client debouncing.

## 5. API Design
- `GET /api/v1/autocomplete?prefix=jav&limit=8` → `200 ["java", "javascript", "java 21", ...]`

## 6. Data Modeling & Database Selection
- In-memory **Trie**, each node storing **precomputed `topK` list** (turns prefix query into pure `O(prefixLen)` — zero subtree DFS at read time!).

**Database choice:** In-memory Trie snapshots (loaded from S3/object store) + CDN edge cache + Kafka/Spark offline aggregation.

## 7. Components & Responsibilities
- CDN Edge, Stateless Trie Read Fleet, Query Log Pipeline (Kafka), Batch Popularity Aggregator (time-decay!), Trie Snapshot Builder.

## 8. Data Flow (Read & Write Paths)
- **Read:** Client debounces 150ms → CDN hit (<20ms) or Trie pod walks `prefix` chars and returns cached `topK` list.
- **Write:** Completed searches go async to Kafka → periodic job weights recency → builds immutable new Trie snapshot → pods swap atomically with zero downtime!

## 9. Synchronous vs. Asynchronous Communication
- Read strictly synchronous in-memory; log ingestion and Trie rebuilds 100% async!

## 10. Caching Strategy
- CDN caches top 1–3 char prefixes (tiny set, massive hit rate!); normalize case/whitespace for better hit rate.

## 11. Scaling Strategy
- Shard Trie by prefix range (`a-g`, `h-m`, ...) if total dictionary exceeds single-machine RAM.

## 12. Security Boundaries
- Filter profanity/PII/harmful queries offline **before** building snapshots; rate-limit scraping.

## 13. Failure Scenarios & Recovery
- Bad snapshot corrupts rankings → instant atomic rollback to previous versioned Trie artifact!

## 14. Bottlenecks
- Viral breaking-news spike missing from daily batch (fix: small real-time streaming boost layer merged with batch Trie!).

## 15. Trade-Offs
- Storing `topK` per node costs extra RAM/build time in exchange for guaranteed `O(L)` p99 read latency!

## 16. Interview Follow-Up Questions
- Typo tolerance (Levenshtein/edit distance or n-grams), personalization, multi-language Unicode tokenization.
