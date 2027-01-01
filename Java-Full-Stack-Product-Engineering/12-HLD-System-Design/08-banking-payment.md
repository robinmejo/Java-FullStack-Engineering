# HLD 08 — Banking & Payment System

## 1. Architecture Diagram
![Banking & Payment System Architecture](../assets/system-design/hld-08-banking-payment.svg)

## 2. Functional Requirements
- Account transfers, deposits/withdrawals, immutable ledger history, idempotent API, fraud screening, reconciliation.

## 3. Non-Functional Requirements
- **Zero data loss, zero double spend, strict auditability, strong ACID consistency (CP)!**

## 4. Capacity Estimation *(Illustrative Back-of-the-Envelope Math)*
- Moderate TPS compared to social media, but **extreme correctness & regulatory requirements**.

## 5. API Design
- `POST /api/v1/transfers` (`Idempotency-Key`) · `GET /api/v1/accounts/{id}/statements?cursor=...`

## 6. Data Modeling & Database Selection
- `accounts(id, currency, balance_cents, version)`, `ledger_entries(id, txn_id, account_id, direction, amount_cents, created_at)` (append-only!), `idempotency_keys`.

**Database choice:** **PostgreSQL (ACID, `SERIALIZABLE` or deterministic `SELECT ... FOR UPDATE`)** — never use an eventually-consistent AP store as the ledger source of truth!

## 7. Components & Responsibilities
- Edge mTLS/WAF, Payment Orchestrator, Risk/Fraud Engine, Double-Entry Ledger Service, PSP Adapters, Daily Reconciliation Worker.

## 8. Data Flow (Read & Write Paths)
- Validate `Idempotency-Key` + payload hash → lock source & target accounts in **sorted ID order** → assert `balance >= amount` → write **two balanced ledger rows** (`debit` + `credit`) + update balances + outbox row in **1 PG transaction!**

## 9. Synchronous vs. Asynchronous Communication
- Ledger commit strictly synchronous ACID; alerts, statements, analytics, and recon async via Outbox + Kafka.

## 10. Caching Strategy
- Cache *only* read-heavy metadata/FX rates — **never cache mutable balance for debit authorization!**

## 11. Scaling Strategy
- Partition `ledger_entries` by month; shard by account/region with clear cross-shard transfer Saga/2PC discipline.

## 12. Security Boundaries
- mTLS, HSM/KMS envelope encryption, PII tokenization, RBAC + maker-checker approvals for large transfers, immutable audit.

## 13. Failure Scenarios & Recovery
- Mid-call PSP timeout → store `UNKNOWN` / `PROCESSING` state; never blindly retry charge without same idempotency key or status query!

## 14. Bottlenecks
- Hot merchant/settlement account lock contention (fix: **sub-account sharding / batch aggregation ledger!**).

## 15. Trade-Offs
- Strict CP consistency & double-entry audit vs. raw horizontal write throughput.

## 16. Interview Follow-Up Questions
- Multi-currency FX lock/quote expiry, chargebacks, reversals vs. deletes, PCI-DSS scope minimization.
