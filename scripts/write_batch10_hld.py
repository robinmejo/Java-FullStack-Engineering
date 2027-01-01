"""Write Batch 10: Domain 12 — HLD Foundations + All 16 Complete System Designs."""

from pathlib import Path

REPO = Path(__file__).resolve().parent.parent / "Java-Full-Stack-Product-Engineering" / "12-HLD-System-Design"


def hld_doc(
    num: str,
    title: str,
    svg: str,
    fr: str,
    nfr: str,
    capacity: str,
    api: str,
    schema: str,
    db_choice: str,
    components: str,
    flow: str,
    sync_async: str,
    cache: str,
    scale: str,
    security: str,
    failures: str,
    bottlenecks: str,
    tradeoffs: str,
    followups: str,
) -> str:
    return f"""# HLD {num} — {title}

## 1. Architecture Diagram
![{title} Architecture](../assets/system-design/{svg})

## 2. Functional Requirements
{fr}

## 3. Non-Functional Requirements
{nfr}

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
{capacity}

## 5. API Design
{api}

## 6. Data Modeling & Database Selection
{schema}

**Database choice:** {db_choice}

## 7. Components & Responsibilities
{components}

## 8. Data Flow (Read & Write Paths)
{flow}

## 9. Synchronous vs. Asynchronous Communication
{sync_async}

## 10. Caching Strategy
{cache}

## 11. Scaling Strategy
{scale}

## 12. Security Boundaries
{security}

## 13. Failure Scenarios & Recovery
{failures}

## 14. Bottlenecks
{bottlenecks}

## 15. Trade-Offs
{tradeoffs}

## 16. Interview Follow-Up Questions
{followups}
"""


SYSTEMS = {
    "01-url-shortener.md": hld_doc(
        "01", "URL Shortener (Bitly / TinyURL)", "hld-01-url-shortener.svg",
        "- Create short alias for long URL (optional custom alias & expiry TTL).\n- Redirect short code to original URL.\n- Track aggregate click analytics.",
        "- Read-heavy (~100:1 read/write).\n- Redirect p95 < 20ms globally; high availability (99.99%).\n- Short code length 7 chars Base62 (`62^7 ≈ 3.5T` unique URLs!).",
        "- 100M new URLs/mo ≈ ~40 writes/sec; 10B redirects/mo ≈ ~4,000 reads/sec (peak ~12k RPS).\n- ~500 bytes/row → ~600 GB/year (easily fits sharded PG/NoSQL + hot Redis subset).",
        "- `POST /api/v1/urls` `{ longUrl, customAlias?, expiresAt? }` → `201 { shortUrl, code }`\n- `GET /{code}` → `302 Found` (tracks analytics) or `301 Moved Permanently` (browser caches — lower server load, less analytics!)",
        "- `urls(code VARCHAR(10) PK, long_url TEXT NOT NULL, user_id BIGINT, expires_at TIMESTAMPTZ, created_at TIMESTAMPTZ)`",
        "PostgreSQL (sharded by `code` hash) or DynamoDB/Cassandra (simple key-value lookup, zero joins needed!).",
        "- API Gateway (rate limit, abuse block), Shorten/Redirect Service, **Key Generation Service (KGS)** allocating non-overlapping integer ranges to each pod, Redis cache, Kafka click events.",
        "- **Write:** validate URL → grab next unused ID from pod range → Base62 encode → persist → return `201`.\n- **Read:** Redis hit → `302` + async Kafka click event; miss → DB → populate Redis (with jittered TTL) → `302`.",
        "- Redirect path strictly synchronous & lean; analytics click logging strictly async via Kafka!",
        "- Cache-aside Redis holding top 20% hot links (~80% of traffic); negative-cache unknown codes (short TTL) to stop penetration attacks.",
        "- Stateless redirect pods auto-scale behind LB; pre-allocated ID ranges eliminate central DB counter contention; shard DB by hash(code).",
        "- Reject `javascript:`/`file:` URLs (XSS/SSRF); scan against malware/phishing lists; rate-limit anonymous creation; non-sequential IDs prevent scraping!",
        "- Redis down → rate-limit + fallback to read replicas; KGS down → pods keep serving from pre-fetched local ID block.",
        "- Hot celebrity link hitting single Redis shard (fix: replicate hot keys or L1 in-pod cache!).",
        "- `301` saves server load but sacrifices accurate click tracking; `302` enables analytics & instant retargeting.",
        "- Custom alias collisions (`UNIQUE` constraint + reserved-word list), expiry cleanup jobs, link preview metadata, geo-routing.",
    ),
    "02-whatsapp.md": hld_doc(
        "02", "WhatsApp (1:1 & Group Messaging)", "hld-02-whatsapp.svg",
        "- 1:1 and group real-time chat (≤ 1,024 members).\n- Sent / Delivered / Read receipts; online/last-seen presence; offline delivery; media sharing; E2EE.",
        "- Low latency (<100–200ms online delivery); high durability (no lost messages); ordered per conversation.",
        "- ~500M DAU, ~20B msgs/day (~230k msgs/sec avg, ~1M peak).\n- Metadata small (~200 bytes/msg → ~4 TB/day raw text, plus encrypted blob media in S3).",
        "- Persistent **WebSocket** frames: `SEND_MSG`, `ACK_SENT`, `ACK_DELIVERED`, `ACK_READ`, `HEARTBEAT`.\n- Media upload: `POST /api/v1/media/presign` → direct S3 upload.",
        "- `messages(chat_id BIGINT, msg_id BIGINT, sender_id BIGINT, ciphertext BYTEA, sent_at TIMESTAMPTZ, PRIMARY KEY (chat_id, msg_id))` (clustered descending for instant latest-50 scroll!).",
        "Wide-column store (**Cassandra / ScyllaDB**) partitioned by `chat_id` for massive write throughput & time-ordered message scans; PostgreSQL for user/group metadata; Redis for live presence.",
        "- Stateful **Chat Gateway** fleet holding WebSockets, **Connection Registry** (Redis: `user_id → gateway_pod`), Message Router, Group Fan-Out Worker, Push Service (APNs/FCM), S3 Media Store.",
        "- Sender → Gateway → persist message (time-sorted Snowflake/TSID!) → `ACK_SENT` → look up recipient gateway → deliver over WS (or enqueue Push if offline) → recipient returns `ACK_DELIVERED`.",
        "- WS send/persist sync; cross-device sync, offline push, and media thumbnails async via queues.",
        "- Redis stores ephemeral online status & `user_id → gw_node` with TTL refreshed by heartbeats.",
        "- Scale WS gateways horizontally (hundreds of thousands of connections/node using epoll/Netty); shard message store by `chat_id`.",
        "- **Signal Protocol E2EE** (server stores only ciphertext!), TLS 1.3 transport, device key verification, rate-limit spam accounts.",
        "- Gateway pod crash → clients reconnect with exponential backoff + jitter, fetch missed msgs since `last_seen_msg_id`.",
        "- Thundering herd on reconnect after outage; hot large group fan-out (handle via async batch fan-out).",
        "- Storing messages on client device vs. cloud backup (multi-device history complicates pure device-only storage).",
        "- Group member removal & key rotation, multi-device sync, typing indicator throttling, message search under E2EE (client-side only!).",
    ),
    "03-instagram.md": hld_doc(
        "03", "Instagram (Photo/Reel Feed & Social Graph)", "hld-03-instagram.svg",
        "- Upload photos/videos, follow/unfollow, like/comment, home feed generation, explore/hashtags.",
        "- Feed load p95 < 200ms; read-heavy (~50:1); eventual consistency ok for likes/follower counts.",
        "- ~50M uploads/day; ~2 MB avg compressed image → ~100 TB/day object storage; CDN serves 95%+ of bytes.",
        "- `POST /api/v1/posts/presign` · `POST /api/v1/posts` · `GET /api/v1/feed?cursor=...` · `POST /api/v1/posts/{id}/like`",
        "- `users`, `follows(follower_id, followee_id)`, `posts(post_id, author_id, media_url, created_at)`, `likes(post_id, user_id)`.",
        "PostgreSQL (sharded by `user_id` or `post_id`) + **Redis Sorted Sets** for precomputed home feed timelines + **S3 + CDN** for media.",
        "- Upload API (pre-signed S3), Kafka image/video processing workers, **Feed Service (Hybrid Fan-Out)**, Redis Timelines, Social Graph Service, Counters Service.",
        "- **Write (post):** Upload to S3 → emit `PostCreated` → normal user (<100k followers): **fan-out-on-write** pushes `post_id` into followers' Redis ZSETs; celebrity (>100k followers): skip push (**fan-out-on-read** merged live at read time!).",
        "- Upload/metadata sync; resizing, transcoding, fan-out, and notification dispatch strictly async via Kafka.",
        "- Redis stores last ~800 `post_id`s per active user + CDN caches immutable media forever (content-hashed URLs!).",
        "- Hybrid fan-out eliminates the celebrity write-amplification storm; paginate via cursor (`post_id`/timestamp).",
        "- Signed URLs for private accounts, MIME/magic-byte validation, strip EXIF GPS metadata for privacy, rate-limit scraping.",
        "- Redis timeline evicted/lost → rebuild lazily from `follows` + `posts` DB query (slower fallback, zero data loss!).",
        "- Celebrity posts blowing up fan-out queues if pure push used; hot like-counter row lock (fix: shard counter or async batch flush!).",
        "- Pure push (fast read, massive write for celebrities) vs. pure pull (slow read, zero write amp) → **Hybrid wins!**",
        "- Ranking ML feed stage, Stories 24h TTL, reels recommendation, shadowban/moderation pipeline.",
    ),
    "04-youtube.md": hld_doc(
        "04", "YouTube (Video Streaming Platform)", "hld-04-youtube.svg",
        "- Resumable video upload, adaptive bitrate streaming (240p–4K HLS/DASH), search, comments, view counts.",
        "- Low start-up latency (TTFF < 1s), zero buffering via ABR, high upload reliability.",
        "- Illustrative: 500k uploads/day × ~100 MB raw ≈ 50 TB/day raw (×3–5× after multi-resolution transcoding!).",
        "- `POST /api/v1/videos/init-upload` (resumable multipart) · `GET /api/v1/videos/{id}/manifest.m3u8` · `GET /api/v1/search?q=...`",
        "- `videos(id, owner_id, status, duration, title, manifest_url)`, `video_renditions(video_id, quality, codec, url)`, `comments`.",
        "S3 Object Storage + CDN (video blobs); Sharded MySQL/Vitess or PostgreSQL (metadata); OpenSearch (search); Kafka → ClickHouse/TSDB (views).",
        "- Upload Service, Transcoding DAG Workers (split into GOP chunks, encode in parallel!), Manifest Packager, CDN Edge, Search & Metadata Services.",
        "- **Upload:** Chunked direct upload to S3 → Kafka job → split video → parallel ffmpeg workers → store HLS segments → update status `READY`.\n- **Play:** Client fetches `.m3u8` manifest → streams nearest CDN segments switching bitrate dynamically.",
        "- Upload metadata sync; transcoding, thumbnailing, captions, moderation, and view-count aggregation strictly async.",
        "- Multi-tier CDN caches top ~5–10% videos accounting for majority of playback bytes; Redis caches hot video metadata.",
        "- Parallel chunk transcoding drops 2-hour encoding to minutes; edge CDN absorbs multi-Tbps egress.",
        "- Signed time-limited URLs / DRM (Widevine/FairPlay) for paid content; virus/content moderation scanning; quota caps.",
        "- Failed transcode chunk → retry single chunk independently (idempotent DAG node!), never restart whole 4K file.",
        "- Egress bandwidth cost dominates! Optimize codec (H.265/AV1) & smart CDN placement.",
        "- Pre-transcode all qualities (fast play, high storage cost) vs. lazy transcode rare resolutions on demand.",
        "- Live streaming (RTMP/WebRTC ingest → low-latency HLS), resume playback checkpoint, duplicate view-count bot filtering.",
    ),
    "05-netflix.md": hld_doc(
        "05", "Netflix (VOD Streaming & Control Plane)", "hld-05-netflix.svg",
        "- Browse personalized catalog, continue watching, multi-profile playback, DRM license exchange, adaptive streaming.",
        "- Control plane 99.99% availability with graceful degradation (never fail homepage if recommendations die!).",
        "- Mostly read-heavy browsing + massive ISP-local egress handled off-cloud by Open Connect Appliances (OCAs).",
        "- `GET /api/v1/browse` · `POST /api/v1/playback/license` · `PUT /api/v1/progress/{titleId}`",
        "- `profiles`, `titles`, `viewing_progress(profile_id, title_id, position_sec, updated_at)`.",
        "Cassandra/CockroachDB (viewing history across regions) + EVCache/Redis (profiles/recs) + Open Connect CDN (media).",
        "- **Control Plane** (API Edge, Playback/DRM, Catalog, Recs, Fallback cache) vs. **Data Plane** (ISP-embedded OCA servers serving video bytes).",
        "- Player asks Control Plane for nearest healthy OCA URLs + DRM license → streams directly from ISP-local OCA!",
        "- Playback auth sync; viewing progress heartbeats & ML feature pipelines async via Kafka.",
        "- Aggressive pre-warming of new releases onto OCAs off-peak overnight before launch morning!",
        "- Multi-region active-active Control Plane for instant regional failover.",
        "- Per-stream DRM license, concurrent device limit, geo-licensing enforcement, mTLS internally.",
        "- Recommendation service down → circuit breaker serves **precomputed generic popular titles fallback**!",
        "- Cross-region failover replication consistency; cold popular launch traffic spikes.",
        "- Precomputing homepage shelves offline reduces p95 latency at the cost of real-time personalization freshness.",
        "- Chaos engineering (Chaos Monkey / FiT), A/B testing framework, subtitle localization.",
    ),
    "06-uber.md": hld_doc(
        "06", "Uber (Geospatial Dispatch & Tracking)", "hld-06-uber.svg",
        "- Driver GPS updates every ~4s, nearby drivers search, fare/ETA estimate, ride match & atomic accept, live tracking.",
        "- Match latency < 1–2s; strict zero double-booking of driver; high write ingestion of GPS pings.",
        "- ~1M active drivers × 1 ping/4s = **~250,000 GPS writes/sec** (mostly ephemeral current location!).",
        "- `POST /api/v1/drivers/location` · `POST /api/v1/rides/estimate` · `POST /api/v1/rides`",
        "- Ephemeral Redis/in-memory **H3 Hex Grid** (`h3_cell → Set<driver_id>`); durable PG `trips(id, rider_id, driver_id, state, fare_cents)`.",
        "Redis/in-memory geospatial index (**H3 / Geohash**) for live mutable pings; PostgreSQL for durable trip/billing ACID state.",
        "- Location Ingestion Service, Geospatial H3 Index, Dispatch Matcher, Surge Pricing Engine, Trip State Machine, ETA/Routing Engine (OSRM/Valhalla).",
        "- Rider requests ride → query k-ring H3 cells around pickup → rank top candidates by **actual road ETA** (not just straight-line!) → send offer sequentially/batch → atomic accept locks driver → persist trip.",
        "- Ride request & accept sync; GPS analytics, fraud detection, and receipt emails async via Kafka.",
        "- Hot driver coordinates live purely in memory/Redis with 30s TTL (stale disconnected drivers drop out automatically!).",
        "- Partition Location Service regionally by **city / H3 cell** (rides rarely cross continents!).",
        "- Driver/rider spoofing checks, anonymized phone proxy numbers, trip encryption, fine-grained RBAC.",
        "- Dispatch cell node crash → rebuild live index within 4s straight from incoming driver GPS pings!",
        "- Stadium/concert surge hotspot overwhelming one H3 cell → rate-limit + async batch matching.",
        "- H3 hexagons give uniform neighbor distances vs. square Geohash distortion near edges/poles.",
        "- Dynamic pricing stability, ride-pooling route optimization, offline GPS buffering on tunnels.",
    ),
    "07-ecommerce.md": hld_doc(
        "07", "E-Commerce Platform (Amazon Core)", "hld-07-ecommerce.svg",
        "- Product catalog & faceted search, shopping cart, checkout, inventory reservation, payment, order tracking, admin.",
        "- Zero overselling; strong consistency on checkout/payment; eventual consistency ok on search index & reviews.",
        "- High read/browse ratio (~100:1 vs checkout), massive spiky flash-sale bursts on checkout!",
        "- `GET /api/v1/products?q=...` · `POST /api/v1/cart/items` · `POST /api/v1/orders` (`Idempotency-Key`)",
        "- `products`, `inventory(sku, warehouse_id, available, reserved, version)`, `orders`, `order_items(unit_price_snapshot)`, `outbox_events`.",
        "PostgreSQL (orders, inventory, payments ACID), OpenSearch (faceted catalog search), Redis (carts + hot catalog cache), Kafka (event sync).",
        "- API Gateway, Catalog/Search Svc, Cart Svc, Order/Checkout Orchestrator, Inventory Svc, Payment Svc, Notification/Shipping Svcs.",
        "- Search hits OpenSearch → checkout checks `Idempotency-Key` → reserves inventory atomically → creates `PENDING` order + outbox → Payment Svc charges → commits stock & notifies.",
        "- Checkout/stock reserve sync; search indexing, emails, shipping label creation, and analytics async via Kafka + Outbox.",
        "- CDN caches static product pages/images; Redis caches cart & hot SKU metadata (NEVER cache final checkout stock truth!).",
        "- Shard orders by `user_id`, search index horizontally scaled with replicas, read replicas for catalog browsing.",
        "- Never trust client-sent price/discount — **always recompute server-side!** OWASP authZ on order ownership.",
        "- Payment timeout → keep order `PENDING_VERIFICATION`, release reservation ONLY after reconciling PSP status!",
        "- Flash-sale hot SKU row contention in DB (fix: waiting room, atomic conditional update, or sharded inventory buckets!).",
        "- Strong stock reserve prevents overselling vs. slight checkout latency & TTL reaper complexity.",
        "- Multi-warehouse split shipment, returns/refunds Saga, abandoned cart cleanup, coupon race conditions.",
    ),
    "08-banking-payment.md": hld_doc(
        "08", "Banking & Payment System", "hld-08-banking-payment.svg",
        "- Account transfers, deposits/withdrawals, immutable ledger history, idempotent API, fraud screening, reconciliation.",
        "- **Zero data loss, zero double spend, strict auditability, strong ACID consistency (CP)!**",
        "- Moderate TPS compared to social media, but **extreme correctness & regulatory requirements**.",
        "- `POST /api/v1/transfers` (`Idempotency-Key`) · `GET /api/v1/accounts/{id}/statements?cursor=...`",
        "- `accounts(id, currency, balance_cents, version)`, `ledger_entries(id, txn_id, account_id, direction, amount_cents, created_at)` (append-only!), `idempotency_keys`.",
        "**PostgreSQL (ACID, `SERIALIZABLE` or deterministic `SELECT ... FOR UPDATE`)** — never use an eventually-consistent AP store as the ledger source of truth!",
        "- Edge mTLS/WAF, Payment Orchestrator, Risk/Fraud Engine, Double-Entry Ledger Service, PSP Adapters, Daily Reconciliation Worker.",
        "- Validate `Idempotency-Key` + payload hash → lock source & target accounts in **sorted ID order** → assert `balance >= amount` → write **two balanced ledger rows** (`debit` + `credit`) + update balances + outbox row in **1 PG transaction!**",
        "- Ledger commit strictly synchronous ACID; alerts, statements, analytics, and recon async via Outbox + Kafka.",
        "- Cache *only* read-heavy metadata/FX rates — **never cache mutable balance for debit authorization!**",
        "- Partition `ledger_entries` by month; shard by account/region with clear cross-shard transfer Saga/2PC discipline.",
        "- mTLS, HSM/KMS envelope encryption, PII tokenization, RBAC + maker-checker approvals for large transfers, immutable audit.",
        "- Mid-call PSP timeout → store `UNKNOWN` / `PROCESSING` state; never blindly retry charge without same idempotency key or status query!",
        "- Hot merchant/settlement account lock contention (fix: **sub-account sharding / batch aggregation ledger!**).",
        "- Strict CP consistency & double-entry audit vs. raw horizontal write throughput.",
        "- Multi-currency FX lock/quote expiry, chargebacks, reversals vs. deletes, PCI-DSS scope minimization.",
    ),
    "09-notification.md": hld_doc(
        "09", "Scalable Notification System", "hld-09-notification.svg",
        "- Send OTP, transactional, and marketing messages via Email, SMS, Push with templates, preferences & delivery tracking.",
        "- OTP p95 < 2s; zero silent drops for critical alerts; strict user rate-limiting & opt-out compliance.",
        "- ~10M–100M notifications/day with huge marketing campaign spikes.",
        "- `POST /api/v1/notifications` (`eventId` idempotency key, `priority`, `channel`, `templateId`, `vars`)",
        "- `notification_logs(event_id PK, user_id, channel, status, attempts, provider_ref)`, `user_preferences`.",
        "PostgreSQL (templates, prefs, audit) + **Kafka priority topics** (`notif.otp`, `notif.tx`, `notif.promo`) + Redis (frequency caps & dedupe).",
        "- Ingest API, Prefs/Cap Checker, Priority Kafka Topics, Channel Worker Fleets, Provider Failover Adapters, DLT & Replay Console.",
        "- Upstream emits event → API validates & deduplicates → routes to priority topic → worker checks pref/rate cap → renders template → sends via SES/Twilio/FCM → stores delivery status.",
        "- Fully async except API accept (`202 Accepted`); critical OTPs use dedicated high-priority consumer pool.",
        "- Redis caches rendered static templates & user preference flags + sliding-window promo caps (e.g., max 3/day!).",
        "- Horizontal worker autoscaling driven by **Kafka consumer lag** per priority topic!",
        "- HTML-escape email template variables; redact OTPs/tokens from logs; HMAC-verify provider delivery webhooks.",
        "- Twilio outage → circuit breaker routes SMS failover to secondary provider (e.g., AWS SNS).",
        "- 500k promo blast starving OTPs if sharing one Kafka topic/pool (solved by **priority topic bulkheads!**).",
        "- At-least-once delivery guarantees no lost OTP vs. needing `event_id` dedupe to avoid double-sending.",
        "- Quiet hours/timezones, bounce/suppression list management, push token pruning.",
    ),
    "10-chat-application.md": hld_doc(
        "10", "Real-Time Chat (Slack / Teams Style)", "hld-10-chat-application.svg",
        "- Persistent channels, threads, DMs, mentions, read cursors, search history, presence, file attachments.",
        "- Sub-200ms fan-out; reliable ordered history; fast full-text channel search.",
        "- Similar WS connection scale to WhatsApp, heavier multi-device cloud history + search indexing.",
        "- WS events + `GET /api/v1/channels/{id}/messages?before=<msgId>&limit=50` · `GET /api/v1/search?q=...`",
        "- `messages(channel_id, msg_id, author_id, body, thread_root_id)`, `channel_members(channel_id, user_id, last_read_msg_id)`.",
        "ScyllaDB/Cassandra or sharded PG (messages), PostgreSQL (workspaces/ACLs), Redis Pub/Sub (live fan-out), OpenSearch (full-text).",
        "- WS Fleet, Channel Service, Redis Pub/Sub (cross-node live broadcast), History Store, Search Indexer, Unread Counter Service.",
        "- Send message → persist with monotonic per-channel ID → publish to Redis Pub/Sub channel → subscribed WS nodes push to active members → async Kafka indexes into OpenSearch.",
        "- Persist + live fan-out fast; search indexing, link unfurling, and email digests async.",
        "- Redis caches active channel member lists & presence (debounced!).",
        "- Separate enterprise workspaces/tenants cleanly; paginate strictly via `msg_id` cursor.",
        "- Check channel membership ACL on **every** message read/write/WS subscribe + strict tenant isolation!",
        "- Redis Pub/Sub drops messages for disconnected nodes (fine — clients sync gap from durable History DB on reconnect!).",
        "- Huge `#general` channel (50k users) presence updates causing O(n²) broadcast storm (fix: only show presence for visible/subscribed slice!).",
        "- Redis Pub/Sub (ephemeral, ultra-fast) vs. Kafka (durable, replayable) — combine DB durability + Pub/Sub speed.",
        "- Thread unread badges, message edit/delete tombstones, Slack Connect cross-org channels.",
    ),
    "11-food-delivery.md": hld_doc(
        "11", "Food Delivery Platform (DoorDash / Swiggy)", "hld-11-food-delivery.svg",
        "- Restaurant discovery by geo/cuisine/open-now, menu cart, order Saga, courier dispatch, live map tracking, ETA.",
        "- Fast search (<200ms); reliable order transitions; resilient tracking even on flaky mobile networks.",
        "- High dinner/lunch peak spikes (5–10× off-peak traffic!).",
        "- `GET /api/v1/restaurants?lat=&lng=` · `POST /api/v1/orders` · WS `/ws/orders/{id}/tracking`",
        "- `restaurants`, `menu_items`, `orders`, `deliveries(order_id, courier_id, status, eta)`, `order_events`.",
        "OpenSearch (geo + cuisine search), PostgreSQL (orders/menus/payments ACID), Redis (courier geo/H3 + carts), Kafka (events).",
        "- Catalog/Geo Search, Order State Machine, Payment Adapter, Courier Dispatch Engine, Live Tracking WS, ETA Predictor.",
        "- Search hits OpenSearch → checkout places order + restaurant webhook → on accept, Dispatch matches nearest courier → courier GPS streams via WS/Redis to customer map.",
        "- Order placement sync; restaurant push, courier dispatch retries, analytics, and ETA retraining async.",
        "- Redis caches popular nearby menus (invalidate on restaurant menu edit!) and live courier coords.",
        "- Regional partitioning by city; autoscale ahead of predictable meal-time peaks.",
        "- Mask customer/courier phone numbers; server-side price/coupon/delivery-fee validation.",
        "- No courier accepts → widen radius progressively, increase surge incentive, alert ops before timeout cancel.",
        "- Dinner-rush surge overwhelming single restaurant tablet / payment gateway (rate-limit/throttle restaurant intake!).",
        "- Batching 2 nearby orders improves unit economics at slight ETA trade-off.",
        "- Out-of-stock item mid-prep substitution flow, COD vs online payment reconciliation, kitchen prep-time ML.",
    ),
    "12-ticket-booking.md": hld_doc(
        "12", "Ticket Booking (Flash Sale / Concert)", "hld-12-ticket-booking.svg",
        "- Event browsing, seat selection, time-boxed holds, payment confirmation, QR ticket generation, zero overselling.",
        "- Survive 100× flash-sale spike cleanly; **absolute zero double-booked seats**.",
        "- 1M users hitting 20k seats at 10:00 AM sharp → burst traffic demands admission control!",
        "- `POST /api/v1/queue/join` · `POST /api/v1/shows/{id}/holds` · `POST /api/v1/bookings/confirm`",
        "- `show_seats(show_id, seat_id, status, version)`, `bookings(id, show_id, seat_id, user_id, status, UNIQUE(show_id, seat_id))`.",
        "PostgreSQL (unbreakable uniqueness source of truth!) + **Redis** (virtual waiting room + fast TTL holds + read-heavy seat map snapshot).",
        "- **Virtual Waiting Room** (token-bucket admission queue), Seat Hold Service (Redis Lua `SET NX EX`), Booking DB Service, Payment Orchestrator, QR/Email Generator.",
        "- Users enter Waiting Room → admitted gradually at DB-safe RPS → select seat → Redis atomic hold (`600s`) → pay → DB confirms inside tx verifying unique `(show_id, seat_id)` → issue signed QR.",
        "- Hold/confirm sync; QR rendering, emails, and seat-map broadcast diffs async.",
        "- Cache seat-map snapshots (1–2s TTL or event-pushed) so 100k browsers don't slam PostgreSQL!",
        "- CDN + Waiting Room absorbs 99% of excess spike **before** traffic ever touches backend/DB!",
        "- Bot protection/rate limit, signed unforgeable QR payloads (HMAC/Ed25519 offline scan!), no seat hoarding (max N per user).",
        "- Payment succeeds after hold expired → auto-refund immediately via Saga compensation + clear UX.",
        "- DB row hotspot on single popular event (completely tamed by Waiting Room admission pacing + Redis hold layer!).",
        "- Waiting Room adds small UX wait but guarantees 100% uptime instead of total site crash!",
        "- Dynamic tiered pricing, adjacent-seat allocation, resale/transfer fraud prevention.",
    ),
    "13-distributed-rate-limiter.md": hld_doc(
        "13", "Distributed Rate Limiter", "hld-13-distributed-rate-limiter.svg",
        "- Throttle requests across API gateways by user, IP, API key, or route tier; return `429` + standard `Retry-After` & `X-RateLimit-*` headers.",
        "- Overhead < 2–5ms p99; accurate enough globally; resilient if rate-limit store degrades.",
        "- 100k+ RPS across dozens of gateway pods; tiny Redis memory per active key (~100 bytes).",
        "- Internal middleware hook (or gRPC `ShouldAllow(key, cost)` returning `{ allowed, remaining, resetAt }`).",
        "- Redis keys: `rl:{tier}:{clientId}` (Hash for Token Bucket `{tokens, last_ts}`, or ZSET/counter pair for Sliding Window Counter).",
        "**Redis Cluster** executing **atomic Lua scripts** (eliminates read-modify-write race conditions across gateway pods!).",
        "- Local L1 coarse guard (in gateway memory) + Distributed Redis Cluster (Lua scripts) + Dynamic Rule Config Service.",
        "- Request hits Gateway → load matching tier rule → execute atomic Lua script on Redis (`refill + check + decrement` in 1 round-trip!) → allow or emit `429`.",
        "- Strictly synchronous & ultra-fast on request path; violation analytics/logs strictly async.",
        "- Rules cached locally in gateway pods (refreshed via pub/sub or short poll); Redis *is* the fast state store.",
        "- Shard Redis Cluster by `{clientId}` hash tag; for global multi-region APIs use **periodic async sync** or sticky edge quotas.",
        "- Never trust spoofed `X-Forwarded-For` — read real client IP from trusted LB hop only!",
        "- Redis unreachable → decide **fail-open** (availability for normal browsing) vs **fail-closed** (strict protection for `/auth/login` or `/payments`!).",
        "- Single global hotspot key (e.g., anonymous NAT IP or huge enterprise API key) hitting one Redis shard.",
        "- Exact sliding window log (`ZSET`, heavy RAM) vs. Sliding Window Counter / Token Bucket (`O(1)` RAM, near-exact!).",
        "- Per-endpoint cost weights (heavy search = 5 tokens), burst vs sustained quotas, gRPC streaming limits.",
    ),
    "14-file-storage.md": hld_doc(
        "14", "File Storage & Sync (Google Drive / Dropbox)", "hld-14-file-storage.svg",
        "- Upload/download large files, folder hierarchy, file versioning, incremental delta sync, sharing ACLs, conflict handling.",
        "- Durable (99.999999999% object storage), fast incremental edits, resume interrupted uploads.",
        "- Splitting files into **4 MB content-addressed chunks** lets editing 1 sentence in a 200 MB file upload only 4 MB + deduplicates identical blocks!",
        "- `POST /api/v1/files/init` · `GET /api/v1/files/{id}/changes?cursor=...` · `POST /api/v1/files/{id}/share`",
        "- `files(id, parent_id, name, current_version)`, `file_versions(id, file_id, version_no, block_hashes[])`, `blocks(sha256 PK, s3_key)`, `acls`.",
        "S3 (encrypted immutable content-addressed blocks) + PostgreSQL (metadata, versions, ACLs) + Notification/Sync Service.",
        "- Chunking Client, Metadata API, Block Storage (S3), Sync/Long-Poll Service, Async Virus Scan & Thumbnail Workers.",
        "- Client chunks file → computes SHA-256 → asks Metadata API which blocks are missing → uploads missing blocks directly to S3 via pre-signed URLs → commits new `file_version` → pushes delta notice to other devices.",
        "- Metadata commit sync; thumbnailing, virus scan, OCR indexing, and offline notifications async.",
        "- Cache hot metadata trees & ACL checks in Redis (invalidate immediately on permission revoke!).",
        "- Shard metadata DB by `workspace_id`/`owner_id`; S3 scales infinitely horizontally.",
        "- Encrypt at rest (KMS) + TLS in transit; strict ACL inheritance checks; short-lived pre-signed URLs; quarantine malware.",
        "- Interrupted upload → resume seamlessly by skipping already-uploaded block hashes; concurrent offline edit → preserve **both** as conflicted copy (never silently overwrite user work!).",
        "- Hot shared company folder syncing to 50k laptops (use fan-out batching + CDN!).",
        "- Content-defined chunking (dedup + tiny diffs) vs. simple whole-file upload (simpler, wasteful for big mutable files).",
        "- Garbage-collecting orphaned unreferenced blocks (ref-counting + delayed sweep), LAN sync, ransomware rollback.",
    ),
    "15-search-autocomplete.md": hld_doc(
        "15", "Search Autocomplete (Typeahead)", "hld-15-search-autocomplete.svg",
        "- Return top 5–10 relevant query suggestions as user types in `< 50–100ms`.",
        "- Ultra-low read latency; tolerate slightly stale popularity rankings (minutes–hours); high read RPS.",
        "- Keystroke RPS is huge (~3–5× actual searches!) even after 150ms client debouncing.",
        "- `GET /api/v1/autocomplete?prefix=jav&limit=8` → `200 [\"java\", \"javascript\", \"java 21\", ...]`",
        "- In-memory **Trie**, each node storing **precomputed `topK` list** (turns prefix query into pure `O(prefixLen)` — zero subtree DFS at read time!).",
        "In-memory Trie snapshots (loaded from S3/object store) + CDN edge cache + Kafka/Spark offline aggregation.",
        "- CDN Edge, Stateless Trie Read Fleet, Query Log Pipeline (Kafka), Batch Popularity Aggregator (time-decay!), Trie Snapshot Builder.",
        "- **Read:** Client debounces 150ms → CDN hit (<20ms) or Trie pod walks `prefix` chars and returns cached `topK` list.\n- **Write:** Completed searches go async to Kafka → periodic job weights recency → builds immutable new Trie snapshot → pods swap atomically with zero downtime!",
        "- Read strictly synchronous in-memory; log ingestion and Trie rebuilds 100% async!",
        "- CDN caches top 1–3 char prefixes (tiny set, massive hit rate!); normalize case/whitespace for better hit rate.",
        "- Shard Trie by prefix range (`a-g`, `h-m`, ...) if total dictionary exceeds single-machine RAM.",
        "- Filter profanity/PII/harmful queries offline **before** building snapshots; rate-limit scraping.",
        "- Bad snapshot corrupts rankings → instant atomic rollback to previous versioned Trie artifact!",
        "- Viral breaking-news spike missing from daily batch (fix: small real-time streaming boost layer merged with batch Trie!).",
        "- Storing `topK` per node costs extra RAM/build time in exchange for guaranteed `O(L)` p99 read latency!",
        "- Typo tolerance (Levenshtein/edit distance or n-grams), personalization, multi-language Unicode tokenization.",
    ),
    "16-logging-monitoring.md": hld_doc(
        "16", "Logging, Metrics & Monitoring Platform", "hld-16-logging-monitoring.svg",
        "- Ingest logs, metrics, and distributed traces from thousands of pods; search logs by `traceId`/service/level; dashboard charts; SLO burn alerts.",
        "- Ingestion must never crash/slow production apps; high write volume; hot/warm/cold retention tiers for cost control!",
        "- Illustrative: 1,000 pods × 200 log lines/s ≈ 200k lines/s (~100 MB/s raw → compressed ~10–20× in cold S3!).",
        "- OTel OTLP/gRPC ingest · `GET /api/v1/logs?traceId=...&from=...&to=...` · PromQL metric queries.",
        "- Time-partitioned log chunks (OpenSearch/Loki) + Time-Series DB labels (`service`, `env`, `status_class` — **low cardinality only!**).",
        "**TSDB (Prometheus/Mimir/VictoriaMetrics)** for metrics + **Loki/OpenSearch** for logs + **Tempo/Jaeger** for traces + **S3** cold archive.",
        "- Pod OTel Agents (non-blocking ring buffer + batching), OTel Collectors (PII scrub, sampling!), Kafka buffer, Storage Writers, Grafana + Alertmanager.",
        "- App writes structured JSON/OTLP → local agent batches → Collector scrubs PII & tail-samples traces → Kafka absorbs outage spikes → writes TSDB/Log store → Alertmanager evaluates SLO rules.",
        "- Completely async & loss-tolerant (drop debug logs before stalling checkout pods!).",
        "- Query cache for repeated dashboard time ranges; roll up raw 10s metrics into 5m/1h downsamples for long-range charts!",
        "- Horizontally scale collectors & ingestors via Kafka partitions; enforce **per-team ingestion quotas**!",
        "- Scrub passwords/JWTs/emails/cards inside Collector **before** indexing; RBAC per team/service logs; immutable audit retention.",
        "- Observability system itself down during outage → **independent external synthetic ping/alerting** + local disk spooling on agents!",
        "- **High-cardinality metric explosion** (putting `userId`/`orderId` as Prometheus label OOMs TSDB!).",
        "- 100% full-text indexing (fast search, huge cost) vs. Loki label-index + compressed S3 chunks (cheaper, slower ad-hoc grep).",
        "- Tail-based trace sampling (keep 100% of errors & slow traces, 1% of healthy!), alert fatigue reduction via SLO burn rates.",
    ),
}

REPO.mkdir(parents=True, exist_ok=True)
(REPO / "00-fundamentals").mkdir(parents=True, exist_ok=True)

(REPO / "README.md").write_text("""# Domain 12 — High-Level Design & System Design (16 Full Systems)

> Every system covers **requirements, NFRs, illustrative capacity math, API design, schema & DB selection, verified SVG architecture diagram, components, data flow, sync/async, caching, scaling, security, failures, bottlenecks, trade-offs, and follow-up questions**.

## Foundations
- [00 — HLD Fundamentals: Scalability, CAP, PACELC, Caching, CDN, Sharding & Backpressure](00-fundamentals/README.md)

## All 16 Complete System Designs
1. [01 — URL Shortener](01-url-shortener.md)
2. [02 — WhatsApp](02-whatsapp.md)
3. [03 — Instagram](03-instagram.md)
4. [04 — YouTube](04-youtube.md)
5. [05 — Netflix](05-netflix.md)
6. [06 — Uber](06-uber.md)
7. [07 — E-Commerce Platform](07-ecommerce.md)
8. [08 — Banking & Payment System](08-banking-payment.md)
9. [09 — Notification System](09-notification.md)
10. [10 — Chat Application](10-chat-application.md)
11. [11 — Food Delivery Platform](11-food-delivery.md)
12. [12 — Ticket Booking System](12-ticket-booking.md)
13. [13 — Distributed Rate Limiter](13-distributed-rate-limiter.md)
14. [14 — File Storage System](14-file-storage.md)
15. [15 — Search Autocomplete](15-search-autocomplete.md)
16. [16 — Logging & Monitoring System](16-logging-monitoring.md)
""", encoding="utf-8")

(REPO / "00-fundamentals" / "README.md").write_text("""# HLD Fundamentals & 45-Minute Interview Framework

![CAP and PACELC Theorems](../../assets/system-design/hld-cap-pacelc.svg)

## Core Concepts Reference
| Concept | Key Engineering Reality |
|---|---|
| **Scalability vs. Performance** | Performance = fast for 1 user; Scalability = stays fast as load/data grows 100× |
| **Availability vs. Reliability** | 99.9% = ~43.8 min/mo downtime; 99.99% = ~4.38 min/mo; Reliability = performs *correctly* without losing data |
| **Latency vs. Throughput** | Track **p50 / p95 / p99** tail latency (never only averages!) alongside RPS |
| **Vertical vs. Horizontal Scaling** | Vertical hits hardware ceiling & SPOF; Horizontal requires stateless pods + distributed state |
| **Load Balancing (L4 vs L7)** | L4 (TCP fast) vs L7 (HTTP path/header routing, TLS termination); health checks eject bad pods |
| **Caching & CDN** | CDN pushes static/media bytes to edge ISPs; Redis cuts DB read latency (handle stampede/penetration/avalanche!) |
| **Replication / Partitioning / Sharding** | Replication scales reads & HA; Partitioning slices 1 DB; Sharding splits writes across N nodes |
| **Queues vs. Event Streaming** | Queues (SQS/RabbitMQ) delete on ack for work items; Streams (Kafka) retain ordered log for replay & fan-out |
| **Backpressure** | Bounded queues + `429`/`503` + consumer pause protect memory from slow downstream cascades |
| **Serverless Trade-Offs** | Great for spiky event jobs & zero ops; watch cold starts, execution limits, and VPC/DB connection spikes |

## 45-Minute SDE-2 System Design Pace
1. **0–5m:** Clarify FRs, NFRs (read/write ratio, consistency, latency), & explicit non-goals.
2. **5–10m:** Quick order-of-magnitude capacity math (only numbers that change the design!).
3. **10–15m:** Core API contracts + DB choice + minimal schema.
4. **15–30m:** Draw clean end-to-end architecture (read path + write path).
5. **30–40m:** Deep dive on the 2 hardest bottlenecks (hot keys, concurrency, failover, caching).
6. **40–45m:** Security, observability, trade-offs, and *"What would you change at 10× scale?"*
""", encoding="utf-8")

for fname, text in SYSTEMS.items():
    (REPO / fname).write_text(text, encoding="utf-8")

print(f"Wrote HLD domain cleanly: {len(SYSTEMS) + 2} files in {REPO}")
