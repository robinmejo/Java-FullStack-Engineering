# Solution COL-01: O(1) LRU Cache

- **Difficulty:** Intermediate → SDE-2 Product-Company Favorite
- **Problem:** [01-lru-cache-and-top-k-frequent.md](../../collections/01-lru-cache-and-top-k-frequent.md)
- **Executable Java 21 Code:** [LruCacheSolution.java](LruCacheSolution.java) *(compiled & tested with JDK 21)*

## Why `HashMap` Alone or `LinkedList` Alone Fails
- `HashMap` alone: `O(1)` lookup, **no usage ordering**.
- `LinkedList` alone: `O(1)` end ops, **`O(n)`** search to locate & move an existing key.
- **`HashMap<Integer, Node>` + Custom Doubly-Linked List:** `O(1)` lookup *directly to the node pointer* + `O(1)` unlink + `O(1)` move-to-front + `O(1)` tail eviction!

## Dry Run (`capacity = 2`)
| Op | Map Keys | List Order (`MRU → LRU`) | Evicted | Return |
|---|---|---|---|---:|
| `put(1,10)` | `{1}` | `[1:10]` | — | — |
| `put(2,20)` | `{1,2}` | `[2:20, 1:10]` | — | — |
| `get(1)` | `{1,2}` | `[1:10, 2:20]` | — | `10` |
| `put(3,30)` | `{1,3}` | `[3:30, 1:10]` | `2` | — |
| `get(2)` | `{1,3}` | `[3:30, 1:10]` | — | `-1` |

## Complexity
- **Time:** `O(1)` average for `get` and `put`.
- **Space:** `O(capacity)` for nodes + pre-sized `HashMap.newHashMap(capacity)`.

## Common Mistakes & Follow-Ups
- **Bug 1:** Storing only `value` inside `Node` — when evicting `tail.prev`, you **need `lru.key`** to call `map.remove(lru.key)`!
- **Bug 2:** Forgetting to move the node to front on **`put(existingKey, newValue)`**!
- **JDK shortcut:** `LinkedHashMap(cap, 0.75f, true)` + overriding `removeEldestEntry`.
- **Production follow-up:** How to make it thread-safe at high RPS? Guarding with `ReentrantLock` serializes reads too (since `get` mutates order!). Production caches like **Caffeine** use Window-TinyLFU with striped ring buffers and async eviction.
