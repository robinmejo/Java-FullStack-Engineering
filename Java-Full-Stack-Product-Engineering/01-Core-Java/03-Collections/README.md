# Java Collections

## Learning Objectives

- Understand the Collection Framework contracts.
- Choose List, Set, Queue, Deque, and Map implementations.
- Explain hashing, collisions, iteration, ordering, and complexity.
- Understand mutability, thread safety, and immutable collections.

## Collection Hierarchy

```text
Collection
  -> List
  -> Set
  -> Queue
Map is separate: it stores key-value associations.
```

`Iterable` supports iteration. `Collection` adds size, insertion, removal, membership, and bulk operations.

## ArrayList vs LinkedList

| Operation | ArrayList | LinkedList |
|---|---|---|
| Get by index | O(1) | O(n) |
| Append | amortized O(1) | O(1) |
| Insert in middle | O(n) | O(n) search plus O(1) link change |
| Memory | compact | object references and node allocations |

ArrayList is usually the default for a List. LinkedList's middle insert advantage is less useful because locating the position still costs linear time.

## Hashing and HashMap

A hash map conceptually:

1. calls `hashCode()` on the key;
2. derives a bucket;
3. compares keys with `equals()`;
4. stores or replaces an entry;
5. retrieves with the same key contract.

HashMap keys must satisfy:

- equal keys have equal hash codes;
- hash codes are consistent while the key participates in hash-based collections;
- mutable hash-key fields must not change while the key is stored.

```java
record EmployeeKey(String companyCode, String employeeNumber) {}
```

A record can be a safe immutable key if its fields never change and no mutable objects are included.

## Hash Collision Dry Run

Assume keys select bucket 3:

| Operation | Bucket 3 state | Result |
|---|---|---|
| Put key A | `[A]` | insert |
| Put key B | `[A, B]` | collision, separate node |
| Get key B | `[A, B]` | compare A then B |
| Put key B2 equal to B | replace B entry | key-value replacement |

Modern HashMap implementations may use linked nodes or tree structures for a high-collision bucket, depending on capacity and threshold.

## Set Implementations

- `HashSet`: no insertion guarantee.
- `LinkedHashSet`: insertion order, extra link overhead.
- `TreeSet`: natural or comparator order, O(log n).

## Queue and Deque

Use `Queue` for FIFO or priority behavior. Use `Deque` for stack or double-ended operations. `PriorityQueue` orders elements for removal, not necessarily iteration.

## Concurrency

Do not read or mutate ordinary collections concurrently. Use immutable snapshots or dedicated concurrent types. `ConcurrentHashMap` supports concurrent operations, but compound operations such as check-then-act can require explicit coordination.

```java
ConcurrentMap<String, Integer> counters = new ConcurrentHashMap<>();
counters.merge("order-123", 1, Integer::sum);
```

`merge` performs an atomic update for the key.

## Iteration and Mutation

Fail-fast iterators detect structural mutation of the collection and throw `ConcurrentModificationException`. This is not a concurrency guarantee; it is a best-effort check.

## Immutable Collections

```java
List<String> codes = List.of("US", "IN", "DE");
Map<String, Integer> limits = Map.of("read", 100, "write", 20);
```

`List.copyOf`, `Set.copyOf`, and `Map.copyOf` create immutable collection views or copies as defined by the JDK implementation contract. Do not rely on mutability.

## Interview Questions

1. ArrayList vs LinkedList.
2. HashMap vs Hashtable.
3. HashMap vs ConcurrentHashMap.
4. HashMap vs TreeMap.
5. Comparable vs Comparator.
6. Fail-fast vs fail-safe.
7. Why do equal keys need equal hash codes?
8. When can iteration and mutation be safe?

## Hands-On Exercises

1. Implement an LRU cache with `LinkedHashMap` and capacity eviction.
2. Build a frequency map and sort entries by count.
3. Demonstrate HashMap retrieval with a mutable key.
4. Compare `HashSet`, `LinkedHashSet`, and `TreeSet`.

## Revision Summary

- ArrayList is the default List.
- HashMap is the default associative map.
- Hash key contract: equals-compatible, stable, and content-matching hash code.
- ConcurrentHashMap supports concurrent operations but not compound atomicity unless a compound method is used.
- Prefer immutable collections for API boundaries and snapshots.
