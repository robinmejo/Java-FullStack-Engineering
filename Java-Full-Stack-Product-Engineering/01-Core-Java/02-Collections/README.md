# Collections: Implementation Choices

See also the [Collections overview](../03-Collections/README.md). This page focuses on selecting an implementation for a workload.

## Selection Guide

| Need | Starting choice | Important caveat |
|---|---|---|
| Ordered indexed sequence | `ArrayList` | Insertions in the middle shift elements |
| Unique membership | `HashSet` | Requires stable `equals` and `hashCode` |
| Unique insertion-ordered values | `LinkedHashSet` | Extra links consume memory |
| Sorted keys | `TreeMap` / `TreeSet` | Comparator must be consistent with intended equality |
| FIFO | `ArrayDeque` | Does not accept null elements |
| Priority access | `PriorityQueue` | Iteration is not sorted order |
| Concurrent key/value access | `ConcurrentHashMap` | Compound workflows still need atomic methods |

## ArrayDeque as a Stack

Prefer `Deque` over the legacy `Stack` class:

```java
Deque<String> history = new ArrayDeque<>();
history.push("home");
history.push("profile");
String current = history.pop(); // profile
```

## Equality Contract

If two objects are equal, their hash codes must match. A map uses the hash to select candidate buckets, then equality to locate the key. Mutating equality-relevant fields while the object is a key can make the entry difficult to find.

## Complexity Reminder

Big-O describes growth, not exact runtime. Allocation, cache locality, hash quality, collection size, and workload distribution also matter. Profile representative workloads before replacing a simple collection with a specialized structure.

## Exercises

1. Implement a recent-page history with `ArrayDeque`.
2. Use a `TreeMap` to answer range queries.
3. Create an immutable key type and test its equality contract.
4. Explain why iterating a `PriorityQueue` does not return sorted elements.
