# Machine Coding Problem MC-01: Thread-Safe Token Bucket Rate Limiter & Parking Lot Core

- **Difficulty:** SDE-2 Machine Coding (60–90 min combined)
- **Concepts Tested:** Strategy pattern, per-key locking, injectable `Clock` (no flaky `sleep()` tests!), clean OOP invariants, concurrency testing
- **Prerequisites:** [LLD 01 — Parking Lot](../../11-LLD/01-parking-lot/README.md) & [LLD 09 — Rate Limiter](../../11-LLD/09-rate-limiter/README.md)

## Prompt
Implement cleanly without frameworks:
1. **`TokenBucketLimiter`:** Per-client burst `capacity` and steady `refillPerSecond`, using an injectable `Clock` interface so tests run in < 1ms without `Thread.sleep()`.
2. **`ParkingLot`:** Concurrent `park()` / `unpark()` across `BIKE`/`CAR` spots with ceiling-hour pricing and double-unpark protection.
3. **`DebtSimplifier` (Splitwise bonus):** Given net integer balances, produce greedy minimal settlements.

## Hints
- Lock **per bucket / per spot**, never globally.
- Always guard invariants in constructors.
- Verify Splitwise net balances sum cleanly to `0`.

---
> When done attempting independently: [Executable Reference Suite](../solutions/machine-coding/LldCoreSystemsSuite.java)
