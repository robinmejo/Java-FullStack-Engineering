# Distributed Payment Processing System

## Goals

Demonstrate idempotency, duplicate handling, state consistency, event processing, retries, recovery, auditability, and security.

## State Model

```text
CREATED -> AUTHORIZING -> AUTHORIZED -> CAPTURING
-> CAPTURED -> SETTLED
         -> FAILED
         -> CANCELLED
```

States and transitions must be protected against invalid changes and repeated events.

## Technical Slice: Guard a State Transition

```sql
UPDATE payment
SET status = 'AUTHORIZED',
    provider_reference = :provider_reference,
    updated_at = CURRENT_TIMESTAMP
WHERE id = :payment_id
  AND status = 'AUTHORIZING';
```

Treat an affected-row count of one as the single successful transition. A count of zero means the payment was missing or no longer in the expected state; read its current state and apply the idempotency contract rather than blindly retrying the side effect. Also bind the idempotency key to a request hash so reusing a key with a different amount or account is rejected.

## Idempotency Record

Store payment key, request hash, status, result, and expiry. Reject mismatched payloads for an existing key rather than returning a misleading result.

## Failure Cases

- Duplicate request
- Network timeout after provider accepted payment
- Event delivered twice
- Consumer crash after side effect
- Provider outage
- Invalid webhook signature
