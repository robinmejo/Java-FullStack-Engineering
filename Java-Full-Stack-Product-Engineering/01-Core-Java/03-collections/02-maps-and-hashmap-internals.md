# Maps, `HashMap` & `HashSet` Internals, and Thread-Safe Collections

## Learning Objectives
1. Trace every step of **`HashMap.put()` and `get()`** (hash perturbation, bucket index, collisions, resizing, JDK 8+ Red-Black treeification).
2. Explain **`HashSet` internals**, **`LinkedHashMap` LRU eviction**, **`TreeMap`**, **`Hashtable`**, and **`ConcurrentHashMap`** internals.
3. Choose the right thread-safe collection and avoid subtle compound race conditions (`get` + `put` even on `ConcurrentHashMap`!).

---

## `HashMap` Internal Working (JDK 8–21)

![HashMap Internals in JDK 8 to 21](../../assets/java/hashmap-internals.svg)

*Figure 1: Key hash perturbation, `(n - 1) & hash` bucket selection, collision chain, and Red-Black treeification (chain ≥ 8 AND table capacity ≥ 64).*

### Exact Step-by-Step `put(key, value)` Flow
1. **Null key check:** `HashMap` permits **one `null` key**, mapped to hash `0` → always **bucket `[0]`**.
2. **Hash perturbation:** `h = key.hashCode(); hash = h ^ (h >>> 16);` — mixes upper 16 bits into lower 16 bits because bucket masking ignores high bits when the table is small.
3. **Lazy table allocation:** First `put()` allocates `Node<K,V>[16]` (power of two!).
4. **Bucket index:** `index = (table.length - 1) & hash` — fast bitwise AND equivalent to `hash % table.length` *only because capacity is a power of two*.
5. **Collision handling:**
   - Empty bucket → insert new `Node`.
   - Matching key (`e.hash == hash && (e.key == key || key.equals(e.key))`) → overwrite value, return old value.
   - Collision chain → append at tail (JDK 8+ fixed the JDK 7 head-insert resize infinite loop!).
6. **Treeification (`TREEIFY_THRESHOLD = 8`, `MIN_TREEIFY_CAPACITY = 64`):**
   - If chain length hits 8 **and** capacity `< 64` → **resize** (double capacity) instead of treeifying.
   - If chain length hits 8 **and** capacity `≥ 64` → convert bucket chain to **Red-Black Tree** (`O(k)` → `O(log k)` worst-case against hash-flooding DoS!).
   - On shrink/removal, `UNTREEIFY_THRESHOLD = 6` reverts back to a linked list (gap of 2 avoids thrashing).
7. **Resize threshold:** `threshold = capacity * loadFactor` (default `16 * 0.75 = 12`). When `size > threshold`, table doubles and nodes re-index cleanly (a node either stays at `i` or shifts to `i + oldCap` depending on the single new high bit!).

> **Pre-sizing tip:** If you know you'll insert `N` entries, call `HashMap.newHashMap(N)` (Java 19+!) instead of `new HashMap<>(N)` — `new HashMap<>(100)` still resizes after 75 entries due to the `0.75` load factor!

### How `HashSet` Works Internally
`HashSet<E>` is simply a thin wrapper around `HashMap<E, Object>` storing every element as a **key** and a shared dummy sentinel `private static final Object PRESENT = new Object();` as the value.

---

## Map Implementations Compared

| Map | Backing | Complexity | Order | Null Key/Val | Thread-Safe? |
|---|---|---|---|---|---|
| `HashMap` | Bucket array + list / RB-tree | `O(1)` avg | None | 1 null key, many null vals | No |
| `LinkedHashMap` | `HashMap` + doubly-linked entries | `O(1)` avg | Insertion (or **access order** for LRU!) | 1 null key, many null vals | No |
| `TreeMap` | Red-Black Tree (`NavigableMap`) | `O(log n)` | Sorted by key / `Comparator` | No null key (natural) | No |
| `Hashtable` *(legacy)* | Synchronized bucket array | `O(1)` avg | None | **No nulls** | Whole-map lock (avoid!) |
| `ConcurrentHashMap` | `CAS` + per-bin `synchronized` (JDK 8+) | `O(1)` avg | None | **No nulls** (avoids ambiguity with absent!) | **Yes — preferred!** |

### Practical Example: 10-Line LRU Cache With `LinkedHashMap`
```java
import java.util.LinkedHashMap;
import java.util.Map;

public class LruCache<K, V> extends LinkedHashMap<K, V> {
    private final int maxSize;

    public LruCache(int maxSize) {
        super(16, 0.75f, true); // true = access-order (get moves entry to tail)
        this.maxSize = maxSize;
    }

    @Override
    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
        return size() > maxSize;
    }
}
```
*(Production caveat: `LinkedHashMap` is not thread-safe — wrap or build a concurrent cache / Caffeine for production!)*

---

## `ConcurrentHashMap` Production Pitfall (Compound Operations!)
In JDK 8–21, `ConcurrentHashMap` uses **lock-free reads** (`volatile` reads), **CAS** for empty bucket inserts, and **`synchronized` on the single bucket head node** for collisions (replaced JDK 7's fixed `Segment[]` array).

```java
// RACE CONDITION even with ConcurrentHashMap! (check-then-act is NOT atomic)
if (!counts.containsKey(word)) {
    counts.put(word, 1);
} else {
    counts.put(word, counts.get(word) + 1); // lost updates!
}

// ATOMIC & CORRECT:
counts.merge(word, 1, Integer::sum);
```
- **Deadlock trap:** Inside `ConcurrentHashMap.computeIfAbsent(k, ...)`, **never** insert/compute another key in the *same* map — recursive bucket locking can deadlock or throw `IllegalStateException("Recursive update")`.

## Self-Assessment
1. Why is `HashMap` capacity always a power of two?
2. Why does `ConcurrentHashMap` forbid `null` keys and `null` values, while `HashMap` allows them?
3. What is the difference between `HashMap.get()` worst-case in JDK 7 vs. JDK 8+?
