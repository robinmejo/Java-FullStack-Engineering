# Collections Framework: Hierarchy, Lists, Sets, Queues, Deques & Complexity

## Learning Objectives
1. Navigate the complete **`Iterable` → `Collection` → `List` / `Set` / `Queue` / `Deque`** hierarchy (and understand why `Map` is separate).
2. Choose the optimal implementation (`ArrayList`, `LinkedList`, `ArrayDeque`, `PriorityQueue`, `HashSet`, `LinkedHashSet`, `TreeSet`) using real **time/memory/cache-locality** trade-offs.
3. Explain **fail-fast iterators**, **immutable collections** (`List.of`, `List.copyOf`), and why legacy `Vector` / `Stack` should be avoided.

---

## Visual Overview

![Java Collections Framework Hierarchy](../../assets/java/collections-hierarchy.svg)

*Figure 1: `Collection` represents sequences/sets/queues of elements, while `Map` represents key→value associations. Java 21 adds `SequencedCollection`, `SequencedSet`, and `SequencedMap` (`getFirst()`, `getLast()`, `reversed()`).*

---

## Complexity & Memory Comparison Table

| Class | Backing Structure | Access / Lookup | Insert/Delete (End) | Insert/Delete (Middle) | Nulls? | Thread-Safe? | Order |
|---|---|---|---|---|---|---|---|
| `ArrayList` | Resizable `Object[]` (1.5× growth) | `get(i)` `O(1)` | Amortized `O(1)` | `O(n)` shift | Yes | No | Insertion |
| `LinkedList` | Doubly-linked nodes | `get(i)` `O(n)` | `O(1)` ends | `O(1)` *once node ref known*, else `O(n)` seek | Yes | No | Insertion |
| `Vector` *(legacy)* | Resizable `Object[]` (2×) | `O(1)` | Amortized `O(1)` | `O(n)` | Yes | Method-sync (slow) | Insertion |
| `Stack` *(legacy)* | Extends `Vector`! | — | `O(1)` push/pop | — | Yes | Method-sync | LIFO |
| `ArrayDeque` | Circular resizable array | Peek `O(1)` | `O(1)` both ends | N/A | **No** | No | FIFO / LIFO |
| `PriorityQueue` | Binary heap (`Object[]`) | Peek min `O(1)` | `O(log n)` | `O(n)` remove(obj) | **No** | No | Heap (min by default) |
| `HashSet` | Backed by `HashMap` | `O(1)` avg | `O(1)` avg | `O(1)` avg | 1 `null` | No | Unordered |
| `LinkedHashSet` | `HashMap` + doubly-linked list | `O(1)` avg | `O(1)` avg | `O(1)` avg | 1 `null` | No | Insertion |
| `TreeSet` | `TreeMap` (Red-Black Tree) | `O(log n)` | `O(log n)` | `O(log n)` | **No** (natural) | No | Sorted |

> **CPU Cache Reality:** Even for frequent insertions, `ArrayList` and `ArrayDeque` usually beat `LinkedList` in real benchmarks because contiguous arrays are CPU-cache friendly and allocate far fewer node objects (less GC pressure!). Prefer `ArrayDeque` over `Stack` and `LinkedList` for stacks/queues.

---

## Fail-Fast vs. Fail-Safe (Weakly Consistent) & `Iterator` / `ListIterator`

- **Fail-fast (`ArrayList`, `HashMap`, `HashSet`):** Track a `modCount`. Modifying the collection structurally during `for-each` or `Iterator` traversal (outside `iterator.remove()`) throws `ConcurrentModificationException` on a **best-effort** basis (never rely on it for concurrency safety!).
- **Weakly consistent / snapshot (`ConcurrentHashMap`, `CopyOnWriteArrayList`):** Never throw `ConcurrentModificationException`; `CopyOnWriteArrayList` copies the backing array on every write — great for **read-heavy, tiny-write** listener lists, terrible for write-heavy lists.
- **`ListIterator`:** Extends `Iterator` for `List`s only — allows bidirectional traversal (`hasPrevious()`/`previous()`), `add()`, `set()`, and index inspection.

```java
import java.util.ArrayList;
import java.util.List;

// Safe removal options in modern Java:
List<String> tags = new ArrayList<>(List.of("java", "deprecated", "spring"));
tags.removeIf(t -> t.equals("deprecated")); // Preferred: single-pass O(n) in ArrayList!
```

---

## Immutable Collections (`List.of` vs. `Collections.unmodifiableList`)

| API | Truly Immutable? | Allows `null`? | Note |
|---|---|---|---|
| `Collections.unmodifiableList(src)` | **No — view only!** Mutating `src` leaks through | Yes | Good only for wrapping a private list nobody else holds |
| `List.of(a, b, c)` (Java 9+) | **Yes** | **No** (throws NPE) | Compact memory; rejects mutation with `UnsupportedOperationException` |
| `List.copyOf(src)` (Java 10+) | **Yes** (copies if mutable, no-op if already unmodifiable!) | **No** | Best for defensive copying in constructors/records |

## Self-Assessment
1. Why is `ArrayList.remove(Integer.valueOf(3))` different from `ArrayList.remove(3)`?
2. Why does `PriorityQueue` iteration (`for (int x : pq)`) **not** yield elements in sorted order?
3. When would you legitimately pick `LinkedHashSet` over `HashSet`?
