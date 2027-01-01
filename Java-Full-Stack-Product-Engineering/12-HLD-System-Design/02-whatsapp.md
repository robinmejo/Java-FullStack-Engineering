# HLD 02 — WhatsApp (1:1 & Group Messaging)

## 1. Architecture Diagram
![WhatsApp (1:1 & Group Messaging) Architecture](../assets/system-design/hld-02-whatsapp.svg)

## 2. Functional Requirements
- 1:1 and group real-time chat (≤ 1,024 members).
- Sent / Delivered / Read receipts; online/last-seen presence; offline delivery; media sharing; E2EE.

## 3. Non-Functional Requirements
- Low latency (<100–200ms online delivery); high durability (no lost messages); ordered per conversation.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- ~500M DAU, ~20B msgs/day (~230k msgs/sec avg, ~1M peak).
- Metadata small (~200 bytes/msg → ~4 TB/day raw text, plus encrypted blob media in S3).

## 5. API Design
- Persistent **WebSocket** frames: `SEND_MSG`, `ACK_SENT`, `ACK_DELIVERED`, `ACK_READ`, `HEARTBEAT`.
- Media upload: `POST /api/v1/media/presign` → direct S3 upload.

## 6. Data Modeling & Database Selection
- `messages(chat_id BIGINT, msg_id BIGINT, sender_id BIGINT, ciphertext BYTEA, sent_at TIMESTAMPTZ, PRIMARY KEY (chat_id, msg_id))` (clustered descending for instant latest-50 scroll!).

**Database choice:** Wide-column store (**Cassandra / ScyllaDB**) partitioned by `chat_id` for massive write throughput & time-ordered message scans; PostgreSQL for user/group metadata; Redis for live presence.

## 7. Components & Responsibilities
- Stateful **Chat Gateway** fleet holding WebSockets, **Connection Registry** (Redis: `user_id → gateway_pod`), Message Router, Group Fan-Out Worker, Push Service (APNs/FCM), S3 Media Store.

## 8. Data Flow (Read & Write Paths)
- Sender → Gateway → persist message (time-sorted Snowflake/TSID!) → `ACK_SENT` → look up recipient gateway → deliver over WS (or enqueue Push if offline) → recipient returns `ACK_DELIVERED`.

## 9. Synchronous vs. Asynchronous Communication
- WS send/persist sync; cross-device sync, offline push, and media thumbnails async via queues.

## 10. Caching Strategy
- Redis stores ephemeral online status & `user_id → gw_node` with TTL refreshed by heartbeats.

## 11. Scaling Strategy
- Scale WS gateways horizontally (hundreds of thousands of connections/node using epoll/Netty); shard message store by `chat_id`.

## 12. Security Boundaries
- **Signal Protocol E2EE** (server stores only ciphertext!), TLS 1.3 transport, device key verification, rate-limit spam accounts.

## 13. Failure Scenarios & Recovery
- Gateway pod crash → clients reconnect with exponential backoff + jitter, fetch missed msgs since `last_seen_msg_id`.

## 14. Bottlenecks
- Thundering herd on reconnect after outage; hot large group fan-out (handle via async batch fan-out).

## 15. Trade-Offs
- Storing messages on client device vs. cloud backup (multi-device history complicates pure device-only storage).

## 16. Interview Follow-Up Questions
- Group member removal & key rotation, multi-device sync, typing indicator throttling, message search under E2EE (client-side only!).
