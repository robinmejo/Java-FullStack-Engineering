# HLD 03 — Instagram (Photo/Reel Feed & Social Graph)

## 1. Architecture Diagram
![Instagram (Photo/Reel Feed & Social Graph) Architecture](../assets/system-design/hld-03-instagram.svg)

## 2. Functional Requirements
- Upload photos/videos, follow/unfollow, like/comment, home feed generation, explore/hashtags.

## 3. Non-Functional Requirements
- Feed load p95 < 200ms; read-heavy (~50:1); eventual consistency ok for likes/follower counts.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- ~50M uploads/day; ~2 MB avg compressed image → ~100 TB/day object storage; CDN serves 95%+ of bytes.

## 5. API Design
- `POST /api/v1/posts/presign` · `POST /api/v1/posts` · `GET /api/v1/feed?cursor=...` · `POST /api/v1/posts/{id}/like`

## 6. Data Modeling & Database Selection
- `users`, `follows(follower_id, followee_id)`, `posts(post_id, author_id, media_url, created_at)`, `likes(post_id, user_id)`.

**Database choice:** PostgreSQL (sharded by `user_id` or `post_id`) + **Redis Sorted Sets** for precomputed home feed timelines + **S3 + CDN** for media.

## 7. Components & Responsibilities
- Upload API (pre-signed S3), Kafka image/video processing workers, **Feed Service (Hybrid Fan-Out)**, Redis Timelines, Social Graph Service, Counters Service.

## 8. Data Flow (Read & Write Paths)
- **Write (post):** Upload to S3 → emit `PostCreated` → normal user (<100k followers): **fan-out-on-write** pushes `post_id` into followers' Redis ZSETs; celebrity (>100k followers): skip push (**fan-out-on-read** merged live at read time!).

## 9. Synchronous vs. Asynchronous Communication
- Upload/metadata sync; resizing, transcoding, fan-out, and notification dispatch strictly async via Kafka.

## 10. Caching Strategy
- Redis stores last ~800 `post_id`s per active user + CDN caches immutable media forever (content-hashed URLs!).

## 11. Scaling Strategy
- Hybrid fan-out eliminates the celebrity write-amplification storm; paginate via cursor (`post_id`/timestamp).

## 12. Security Boundaries
- Signed URLs for private accounts, MIME/magic-byte validation, strip EXIF GPS metadata for privacy, rate-limit scraping.

## 13. Failure Scenarios & Recovery
- Redis timeline evicted/lost → rebuild lazily from `follows` + `posts` DB query (slower fallback, zero data loss!).

## 14. Bottlenecks
- Celebrity posts blowing up fan-out queues if pure push used; hot like-counter row lock (fix: shard counter or async batch flush!).

## 15. Trade-Offs
- Pure push (fast read, massive write for celebrities) vs. pure pull (slow read, zero write amp) → **Hybrid wins!**

## 16. Interview Follow-Up Questions
- Ranking ML feed stage, Stories 24h TTL, reels recommendation, shadowban/moderation pipeline.
