# Project 2 — Secure Banking Application

> **Status note:** Architecture blueprints, PostgreSQL DDL, Spring Boot / Angular code snippets, tests, Docker, and CI/CD configurations below are complete reference designs (not deployed live in this offline sandbox).

## 1. Overview
Financial-grade core banking portal (**Java 21, Spring Boot, PostgreSQL 16, Angular 19+, Spring Security**) prioritizing **ledger correctness, zero double-spend, concurrency safety, and immutable auditability**.

## 2. Business Problem
Eliminate lost updates, duplicate transfers on network retries, floating-point penny drift, and mutable balance corruption.

## 3. Functional Requirements
- User onboarding/login, account creation, balance & paginated statement view, **idempotent internal transfers**, immutable double-entry ledger, reversal (never delete!), RBAC (`CUSTOMER`, `AUDITOR`, `ADMIN`).

## 4. Non-Functional Requirements
- **Strong ACID (CP)**; zero lost/duplicated transfers; p95 transfer < 300ms; full regulatory audit trail.

## 5. Roles & Permissions
- `CUSTOMER`: own accounts & transfers only.
- `AUDITOR`: read-only ledger/audit inspection.
- `ADMIN`: freeze/unfreeze accounts (maker-checker for adjustments).

## 6. Architecture Diagram
![Secure Banking Application Architecture](../../assets/projects/p2-banking-arch.svg)

## 7. Component Responsibilities
- Auth/Security layer, Transfer Orchestrator (`Idempotency-Key`), Deterministic Account Locker, Double-Entry Ledger Writer, Angular Account/Transfer UI.

## 8. Database Schema (PostgreSQL 16)
```sql
CREATE TABLE accounts (
    account_id    BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    owner_user_id BIGINT NOT NULL,
    currency      CHAR(3) NOT NULL,
    balance_cents BIGINT NOT NULL CHECK (balance_cents >= 0),
    status        VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
    version       BIGINT NOT NULL DEFAULT 0
);
CREATE TABLE idempotency_keys (
    idem_key      VARCHAR(80) PRIMARY KEY,
    user_id       BIGINT NOT NULL,
    payload_hash  CHAR(64) NOT NULL,
    response_json JSONB,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE TABLE ledger_entries (
    entry_id      BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    txn_id        UUID NOT NULL,
    account_id    BIGINT NOT NULL REFERENCES accounts(account_id),
    direction     VARCHAR(6) NOT NULL CHECK (direction IN ('DEBIT','CREDIT')),
    amount_cents  BIGINT NOT NULL CHECK (amount_cents > 0),
    created_at    TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
CREATE INDEX idx_ledger_acct_created ON ledger_entries(account_id, created_at DESC, entry_id DESC);
```

## 9. ER Diagram
![Secure Banking Application ER Diagram](../../assets/projects/p2-banking-er.svg)

## 10. API Specification
- `POST /api/v1/transfers` (Header: `Idempotency-Key` **mandatory!**)
- `GET /api/v1/accounts/{id}/statements?cursor=&limit=20`

## 11. Authentication & Authorization
JWT + short TTL + step-up/OTP verification hook for high-value transfers; strict SQL ownership filter `owner_user_id = :callerId` preventing IDOR!

## 12. Backend Implementation (Spring Boot / Java 21)
```java
// Always lock accounts in ascending ID order to eliminate circular-wait deadlocks!
long first = Math.min(fromId, toId), second = Math.max(fromId, toId);
List<Account> locked = accountRepo.findTwoForUpdate(first, second); // ORDER BY account_id FOR UPDATE
Account src = first == fromId ? locked.get(0) : locked.get(1);
Account dst = first == toId ? locked.get(0) : locked.get(1);
if (!src.getCurrency().equals(dst.getCurrency())) throw new CurrencyMismatchException();
if (src.getBalanceCents() < amountCents) throw new InsufficientFundsException();
src.debit(amountCents);
dst.credit(amountCents);
UUID txnId = UUID.randomUUID();
ledgerRepo.saveAll(List.of(LedgerEntry.debit(txnId, fromId, amountCents), LedgerEntry.credit(txnId, toId, amountCents)));
```

## 13. Frontend Implementation (Angular 19+ / TypeScript)
Angular Transfer form generates a **UUID `Idempotency-Key` per user submit intent**, disables button (`exhaustMap` prevents double-click!), renders clear `409`/`422`/`503` guidance, cursor-paginated statements.

## 14. Validation & Error Handling
Positive `amount_cents`, same-account transfer rejected, currency match enforced, `Idempotency-Key` + SHA-256 payload hash mismatch → `422 Unprocessable Entity`.

## 15. Unit Tests
Double-entry sum invariant (`debit == credit`), insufficient funds, currency mismatch, payload-hash tampering.

## 16. Integration Tests
Testcontainers PG **concurrency stress**: 20 simultaneous opposing transfers `A→B` and `B→A` → **zero deadlocks, total system balance strictly conserved!**

## 17. End-to-End Tests
Customer transfers funds, double-clicks Pay, refreshes statement — strictly **1 transfer** posted.

## 18. Docker & Local Compose
Docker Compose with PostgreSQL 16 (configured `statement_timeout`, `idle_in_transaction_session_timeout`) + Spring Boot + Angular Nginx.

## 19. CI/CD Pipeline
Automated CI security scan (SAST + CVE check) + mandatory Testcontainers concurrency suite before merge.

## 20. Deployment Strategy
Blue-green deploy; strict RDS Multi-AZ + KMS encryption + PITR backups tested quarterly.

## 21. Logging & Monitoring
Track transfer success/conflict/insufficient-funds rates, lock wait duration, daily automated **reconciliation alert** checking `accounts.balance == SUM(ledger_entries)`!

## 22. Performance Considerations
Keyset cursor pagination on `ledger_entries` `(created_at DESC, entry_id DESC)`; monthly partitioning for old ledger rows.

## 23. Security Controls
Zero PAN/secrets logged, strict IDOR tests on every account/statement endpoint, maker-checker admin controls.

## 24. Failure Scenarios
Deadlock `40P01` (prevented by sorted locking + bounded retry fallback); client timeout mid-transfer (safe replay via `Idempotency-Key`!).

## 25. Troubleshooting Guide
Inspect `pg_stat_activity` + `pg_locks` if latency spikes; verify `SUM(CREDIT) - SUM(DEBIT)` reconciliation report.

## 26. Key Trade-Offs
Pessimistic `SELECT ... FOR UPDATE` in sorted order beats optimistic `@Version` under *heavy* contention on hot settlement accounts (fewer wasted retries!).

## 27. Future Enhancements
External ACH/UPI rails via async Saga, scheduled recurring transfers, multi-currency FX quote locking, fraud rules engine.

## 28. How to Explain This Project in an SDE-2 Interview
Lead with the **3 financial invariants**: minor integer units (no floats!), sorted-ID locking (zero deadlocks!), and `Idempotency-Key` + immutable double-entry ledger!
