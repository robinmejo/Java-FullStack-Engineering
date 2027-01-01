# Secure Banking Application

## Scope

Implement user registration/login, accounts, balance inquiry, fund transfer, transaction history, audit logs, and role authorization.

## Financial Correctness

A transfer must debit and credit atomically or use a durable state machine that can recover. A repeated transfer must not create a second debit or credit. Money must use an integer minor unit or a decimal database type defined with scale, and never floating point.

## Required Flow

1. Validate payer, payee, amount, and status.
2. Acquire or test the required locking strategy.
3. Create a pending transfer.
4. Debit payer.
5. Credit payee.
6. Complete transfer.

The exact implementation and compensation depend on whether only one database or remote ledgers are used.

## Technical Slice: Atomic Debit

Use a conditional database update so checking available funds and decrementing them occur as one statement:

```sql
UPDATE account
SET balance_minor = balance_minor - :amount
WHERE id = :account_id
  AND balance_minor >= :amount;
```

Require `amount > 0`, and treat an affected-row count of zero as “missing account or insufficient funds” according to the API contract. In a single-database transfer, execute debit, credit, and transfer-record insertion in one transaction. Add a unique constraint for the idempotency key and handle concurrent duplicate submissions; a pre-check alone is not sufficient. For cross-database ledgers, use a recoverable state machine rather than claiming a local transaction is distributed atomicity.

## Security

- Strong password hashing
- MFA-ready design
- Authorization at account and operation level
- Idempotency key
- Audit trail
- Encrypted secrets
- Sensitive data redaction

## Tests

- Insufficient funds
- Duplicate transfer key
- Deadlock/lost update
- Concurrent transfer
- Unauthorized account access
- Partial failure recovery
