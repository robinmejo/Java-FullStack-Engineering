# LLD 08 — Payment System

1. **Requirements:** Initiate charge, authorize/capture, partial/full refund; **strict idempotency** preventing double-charging on retries; immutable double-entry ledger; pluggable payment gateways (Stripe/Razorpay/UPI).
2. **Assumptions:** Amount stored in **minor currency units (`long cents/paise`)** + ISO-4217 currency code.
3. **Entities & Responsibilities:** `PaymentService`, `Payment` (`INITIATED → AUTHORIZED → CAPTURED / FAILED / REFUNDED`), `IdempotencyStore`, `PaymentGateway` port, `LedgerRecorder`.
4. **Relationships:** `PaymentService` locks `IdempotencyStore` → calls `PaymentGateway` → transitions `Payment` → appends balanced debit/credit rows to `LedgerRecorder`.
5. **Pattern Selection:** **Adapter** (`PaymentGateway`), **State** (`PaymentState`), **Command** (audit/replayable intent).
6. **UML Class Diagram:**
   ![Payment System UML](../../assets/lld/08-payment-system-uml.svg)
7. **Critical Double-Entry Invariant:** Every movement records balanced entries (`SUM(debits) == SUM(credits)`): e.g., Customer Wallet `-1000`, Merchant Escrow `+970`, Platform Fee `+30`. **Never `UPDATE` a ledger row — append a reversal row!**
8. **Execution Flow:** Check `idempotencyKey` (same key + different payload hash → reject `422`!) → persist `INITIATED` → call external PSP *outside DB tx* with timeout → reconcile/update state → append ledger entries → publish outbox event.
9. **Testing:** Replayed identical `Idempotency-Key` returns cached response with **1 gateway call**; mismatched payload rejected; gateway timeout leaves `PENDING` for reconciliation job.
10. **Concurrency:** DB unique constraint on `idempotency_key` beats in-memory `Map` checks across multi-pod deployments.
11. **Trade-Offs:** Strong consistency adds slight latency vs. zero tolerance for duplicate/lost money.
12. **Interview Discussion & Follow-Ups:** Webhook signature verification (HMAC + replay window), chargebacks, daily PSP settlement reconciliation.
