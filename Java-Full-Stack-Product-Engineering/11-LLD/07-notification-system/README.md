# LLD 07 — Notification System

1. **Requirements:** Multi-channel delivery (`EMAIL`, `SMS`, `PUSH`); templated payloads; user channel preferences & opt-out; per-user rate capping; retries with exponential backoff; dead-letter queue for permanent failures.
2. **Assumptions:** Async worker pool handles delivery; critical OTP/transactional alerts bypass promo opt-outs.
3. **Entities & Responsibilities:** `NotificationService`, `NotificationChannel` interface, `EmailChannel`/`SmsChannel`/`PushChannel`, `TemplateRenderer`, `RetryPolicy`, `PreferenceRepository`.
4. **Relationships:** `NotificationService` checks preferences → renders template → dispatches via `Map<Channel, NotificationChannel>` wrapped in `RetryPolicy`.
5. **Pattern Selection:** **Strategy** (`NotificationChannel`), **Adapter** (SES/Twilio/FCM SDKs), **Decorator** (retry, metrics, rate-limit wrappers around channels).
6. **UML Class Diagram:**
   ![Notification System UML](../../assets/lld/07-notification-system-uml.svg)
7. **Core Java Sketch:** Inject `List<NotificationChannel>` → map by `channelType()` → execute outside caller DB transaction with idempotency key (`notificationId`) to prevent duplicate SMS spam.
8. **Execution Flow:** Validate request → check dedupe key → check prefs/quiet hours → render template (**HTML-escape user variables for Email XSS safety!**) → dispatch with timeout & retry → log delivery status.
9. **Testing:** Opted-out user skipped for `PROMO` yet receives `OTP`; transient `503` retries & succeeds; permanent `400 invalid phone` skips retry and goes straight to DLT.
10. **Concurrency:** Separate executor/bulkhead queues per priority (`OTP` never starved behind 500k marketing emails!).
11. **Trade-Offs:** Sync dispatch is simple for <5 RPS; high throughput requires Kafka priority topics.
12. **Interview Discussion & Follow-Ups:** Provider failover (Twilio down → fallback to SNS), batch digests, tracking opens/bounces via webhooks.
