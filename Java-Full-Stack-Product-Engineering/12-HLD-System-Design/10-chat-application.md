# HLD 10 — Real-Time Chat (Slack / Teams Style)

## 1. Architecture Diagram
![Real-Time Chat (Slack / Teams Style) Architecture](../assets/system-design/hld-10-chat-application.svg)

## 2. Functional Requirements
- Persistent channels, threads, DMs, mentions, read cursors, search history, presence, file attachments.

## 3. Non-Functional Requirements
- Sub-200ms fan-out; reliable ordered history; fast full-text channel search.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Similar WS connection scale to WhatsApp, heavier multi-device cloud history + search indexing.

## 5. API Design
- WS events + `GET /api/v1/channels/{id}/messages?before=<msgId>&limit=50` · `GET /api/v1/search?q=...`

## 6. Data Modeling & Database Selection
- `messages(channel_id, msg_id, author_id, body, thread_root_id)`, `channel_members(channel_id, user_id, last_read_msg_id)`.

**Database choice:** ScyllaDB/Cassandra or sharded PG (messages), PostgreSQL (workspaces/ACLs), Redis Pub/Sub (live fan-out), OpenSearch (full-text).

## 7. Components & Responsibilities
- WS Fleet, Channel Service, Redis Pub/Sub (cross-node live broadcast), History Store, Search Indexer, Unread Counter Service.

## 8. Data Flow (Read & Write Paths)
- Send message → persist with monotonic per-channel ID → publish to Redis Pub/Sub channel → subscribed WS nodes push to active members → async Kafka indexes into OpenSearch.

## 9. Synchronous vs. Asynchronous Communication
- Persist + live fan-out fast; search indexing, link unfurling, and email digests async.

## 10. Caching Strategy
- Redis caches active channel member lists & presence (debounced!).

## 11. Scaling Strategy
- Separate enterprise workspaces/tenants cleanly; paginate strictly via `msg_id` cursor.

## 12. Security Boundaries
- Check channel membership ACL on **every** message read/write/WS subscribe + strict tenant isolation!

## 13. Failure Scenarios & Recovery
- Redis Pub/Sub drops messages for disconnected nodes (fine — clients sync gap from durable History DB on reconnect!).

## 14. Bottlenecks
- Huge `#general` channel (50k users) presence updates causing O(n²) broadcast storm (fix: only show presence for visible/subscribed slice!).

## 15. Trade-Offs
- Redis Pub/Sub (ephemeral, ultra-fast) vs. Kafka (durable, replayable) — combine DB durability + Pub/Sub speed.

## 16. Interview Follow-Up Questions
- Thread unread badges, message edit/delete tombstones, Slack Connect cross-org channels.
