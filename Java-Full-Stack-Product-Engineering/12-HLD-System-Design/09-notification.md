# HLD 09 — Scalable Notification System

## 1. Architecture Diagram
![Scalable Notification System Architecture](../assets/system-design/hld-09-notification.svg)

## 2. Functional Requirements
- Send OTP, transactional, and marketing messages via Email, SMS, Push with templates, preferences & delivery tracking.

## 3. Non-Functional Requirements
- OTP p95 < 2s; zero silent drops for critical alerts; strict user rate-limiting & opt-out compliance.

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- ~10M–100M notifications/day with huge marketing campaign spikes.

## 5. API Design
- `POST /api/v1/notifications` (`eventId` idempotency key, `priority`, `channel`, `templateId`, `vars`)

## 6. Data Modeling & Database Selection
- `notification_logs(event_id PK, user_id, channel, status, attempts, provider_ref)`, `user_preferences`.

**Database choice:** PostgreSQL (templates, prefs, audit) + **Kafka priority topics** (`notif.otp`, `notif.tx`, `notif.promo`) + Redis (frequency caps & dedupe).

## 7. Components & Responsibilities
- Ingest API, Prefs/Cap Checker, Priority Kafka Topics, Channel Worker Fleets, Provider Failover Adapters, DLT & Replay Console.

## 8. Data Flow (Read & Write Paths)
- Upstream emits event → API validates & deduplicates → routes to priority topic → worker checks pref/rate cap → renders template → sends via SES/Twilio/FCM → stores delivery status.

## 9. Synchronous vs. Asynchronous Communication
- Fully async except API accept (`202 Accepted`); critical OTPs use dedicated high-priority consumer pool.

## 10. Caching Strategy
- Redis caches rendered static templates & user preference flags + sliding-window promo caps (e.g., max 3/day!).

## 11. Scaling Strategy
- Horizontal worker autoscaling driven by **Kafka consumer lag** per priority topic!

## 12. Security Boundaries
- HTML-escape email template variables; redact OTPs/tokens from logs; HMAC-verify provider delivery webhooks.

## 13. Failure Scenarios & Recovery
- Twilio outage → circuit breaker routes SMS failover to secondary provider (e.g., AWS SNS).

## 14. Bottlenecks
- 500k promo blast starving OTPs if sharing one Kafka topic/pool (solved by **priority topic bulkheads!**).

## 15. Trade-Offs
- At-least-once delivery guarantees no lost OTP vs. needing `event_id` dedupe to avoid double-sending.

## 16. Interview Follow-Up Questions
- Quiet hours/timezones, bounce/suppression list management, push token pruning.
