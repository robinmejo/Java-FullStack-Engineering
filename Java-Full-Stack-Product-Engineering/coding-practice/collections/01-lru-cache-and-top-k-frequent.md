# Problem COL-01: O(1) LRU Cache (Custom Doubly-Linked List + `HashMap`)

- **Difficulty:** Intermediate → SDE-2 Product-Company Favorite
- **Concepts Tested:** `HashMap`, doubly-linked list, dummy head/tail sentinels, `O(1)` eviction, `LinkedHashMap` comparison
- **Prerequisite:** [Maps & HashMap Internals](../../01-Core-Java/03-collections/02-maps-and-hashmap-internals.md)

## Problem Statement
Design an in-memory **Least Recently Used (LRU) Cache** supporting `get(int key)` and `put(int key, int value)` — **both in `O(1)` average time** — with fixed positive capacity. Evict the least recently used entry when inserting beyond capacity.

## Input & Output
- `new LruCache(int capacity)`
- `int get(int key)` → returns value if present, else `-1` (marks key as most recently used).
- `void put(int key, int value)` → inserts or updates value (marks key as most recently used); evicts LRU if size exceeds capacity.

## Constraints
- `1 <= capacity <= 10_000`
- Up to `200_000` operations

## Example Trace
`capacity = 2`: `put(1,1)` → `put(2,2)` → `get(1)` returns `1` → `put(3,3)` evicts key **`2`** → `get(2)` returns `-1` → `get(3)` returns `3`.

## Clarifying Questions to Ask Before Coding
1. Should it be implemented from scratch (`HashMap` + custom DLL) or using JDK `LinkedHashMap`? *(In interviews, build from scratch!)*
2. Is thread safety required? (Note lock overhead vs single-threaded core!)
3. Can values be `-1` or `null`?

## Progressive Hints
- **Hint 1:** `HashMap<Integer, Node>` gives `O(1)` key lookup; a doubly-linked list gives `O(1)` move-to-front and tail removal.
- **Hint 2:** Dummy `head` and `tail` sentinel nodes eliminate **every** null-pointer edge case during insert/remove!
- **Hint 3:** Keep two tiny helpers: `removeNode(Node n)` and `addToFront(Node n)`.

---
> When finished attempting independently, compare with: [Solution COL-01](../solutions/collections/01-lru-cache-solution.md)
