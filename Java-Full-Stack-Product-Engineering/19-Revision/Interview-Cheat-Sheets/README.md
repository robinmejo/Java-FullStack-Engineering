# Interview Cheat Sheets

## DSA Problem Explanation

1. Restate problem and constraints.
2. Ask about duplicates, order, and empty input.
3. Give brute force and complexity.
4. Identify pattern and invariant.
5. Implement readable code.
6. Dry-run edge cases.
7. State complexity and follow-ups.

Binary search example:

```java
int low = 0, high = values.length - 1;
while (low <= high) {
    int mid = low + (high - low) / 2;
    if (values[mid] == target) return mid;
    if (values[mid] < target) low = mid + 1;
    else high = mid - 1;
}
return -1;
```

Explain why the input must be sorted, why the interval uses `low <= high`, and why computing `mid` this way avoids integer overflow.

## LLD

Requirements -> assumptions -> entities -> responsibilities -> APIs -> relationships -> concurrency -> tests -> tradeoffs.

Before implementation, define one invariant in a testable form—for a parking lot, “a spot cannot be assigned to two active tickets.”

## HLD

Requirements -> estimates -> API -> data model -> architecture -> bottlenecks -> scaling -> resilience -> security -> tradeoffs.

For an idempotent write, show the contract:

```text
same idempotency key + same request -> same saved result
same key + different request -> explicit conflict
```

## Behavioral Answer

Situation -> task -> actions you personally took -> measurable result -> learning.

## Project Deep Dive

Explain user problem, architecture, your contribution, constraints, failure cases, observability, tradeoffs, and what you would change next.
