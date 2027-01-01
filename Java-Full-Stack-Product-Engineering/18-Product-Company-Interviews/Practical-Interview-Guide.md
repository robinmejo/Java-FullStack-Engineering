# Practical and Behavioral Interview Guide

## Machine Coding

1. Ask constraints and ambiguities.
2. Define entities and interfaces.
3. Implement the happy path.
4. Add edge cases.
5. Extract testable behavior.
6. Run a sample.
7. Explain complexity and limitations.

For a booking API, first state the invariant: “one seat can have at most one confirmed booking.” Then choose where to enforce it (for example, a unique constraint or atomic reservation) and write a concurrency test. A clean class design alone does not prevent double booking.

## Code Review

Identify correctness, compatibility, security, data loss, concurrency, testability, observability, and rollback. Separate blocking findings from suggestions.

Use a review comment format:

```text
Finding: concurrent checkout can reserve the same final stock unit.
Impact: inventory may become negative or orders cannot be fulfilled.
Evidence: two transactions both read quantity=1 before decrement.
Request: use an atomic conditional update and test concurrent requests.
```

## Debugging Example

If an API returns 500 only for a detail page, compare the failing request's trace with a successful one. Check whether response serialization accesses a lazy JPA association outside the transaction; verify generated SQL and the exception before choosing a DTO/fetch-plan fix.

## Production Incident

Explain mitigation, diagnosis, rollback or recovery, root cause, contributing factors, and follow-up validation. Avoid presenting a root-cause label as evidence.

## Project Deep Dive

Prepare:

- problem and users;
- architecture and components;
- scale and performance;
- database design;
- security;
- failures;
- your specific decisions;
- tradeoffs and what you would improve.
