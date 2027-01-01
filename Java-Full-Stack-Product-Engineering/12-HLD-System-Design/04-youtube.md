# HLD 04 — YouTube (Video Streaming Platform)

## 1. Architecture Diagram
![YouTube (Video Streaming Platform) Architecture](../assets/system-design/hld-04-youtube.svg)

## 2. Functional Requirements
- Resumable video upload, adaptive bitrate streaming (240p–4K HLS/DASH), search, comments, view counts.

## 3. Non-Functional Requirements
- Low start-up latency (TTFF < 1s), zero buffering via ABR, high upload reliability.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Illustrative: 500k uploads/day × ~100 MB raw ≈ 50 TB/day raw (×3–5× after multi-resolution transcoding!).

## 5. API Design
- `POST /api/v1/videos/init-upload` (resumable multipart) · `GET /api/v1/videos/{id}/manifest.m3u8` · `GET /api/v1/search?q=...`

## 6. Data Modeling & Database Selection
- `videos(id, owner_id, status, duration, title, manifest_url)`, `video_renditions(video_id, quality, codec, url)`, `comments`.

**Database choice:** S3 Object Storage + CDN (video blobs); Sharded MySQL/Vitess or PostgreSQL (metadata); OpenSearch (search); Kafka → ClickHouse/TSDB (views).

## 7. Components & Responsibilities
- Upload Service, Transcoding DAG Workers (split into GOP chunks, encode in parallel!), Manifest Packager, CDN Edge, Search & Metadata Services.

## 8. Data Flow (Read & Write Paths)
- **Upload:** Chunked direct upload to S3 → Kafka job → split video → parallel ffmpeg workers → store HLS segments → update status `READY`.
- **Play:** Client fetches `.m3u8` manifest → streams nearest CDN segments switching bitrate dynamically.

## 9. Synchronous vs. Asynchronous Communication
- Upload metadata sync; transcoding, thumbnailing, captions, moderation, and view-count aggregation strictly async.

## 10. Caching Strategy
- Multi-tier CDN caches top ~5–10% videos accounting for majority of playback bytes; Redis caches hot video metadata.

## 11. Scaling Strategy
- Parallel chunk transcoding drops 2-hour encoding to minutes; edge CDN absorbs multi-Tbps egress.

## 12. Security Boundaries
- Signed time-limited URLs / DRM (Widevine/FairPlay) for paid content; virus/content moderation scanning; quota caps.

## 13. Failure Scenarios & Recovery
- Failed transcode chunk → retry single chunk independently (idempotent DAG node!), never restart whole 4K file.

## 14. Bottlenecks
- Egress bandwidth cost dominates! Optimize codec (H.265/AV1) & smart CDN placement.

## 15. Trade-Offs
- Pre-transcode all qualities (fast play, high storage cost) vs. lazy transcode rare resolutions on demand.

## 16. Interview Follow-Up Questions
- Live streaming (RTMP/WebRTC ingest → low-latency HLS), resume playback checkpoint, duplicate view-count bot filtering.
