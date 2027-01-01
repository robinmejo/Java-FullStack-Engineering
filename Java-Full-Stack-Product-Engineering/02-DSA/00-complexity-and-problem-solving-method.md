# Big O Complexity & Constraint-Driven Pattern Selection

## 1. Big O Growth Reference (Rule of Thumb: ~`10^8` simple ops/sec)

| Constraint `n` | Typical Target Time | Common Patterns |
|---|---|---|
| `n <= 20` | `O(2^n)` or `O(n!)` | Backtracking, recursion, bitmask DP |
| `n <= 500` | `O(n^3)` | Floyd-Warshall, interval DP, triple nested loop |
| `n <= 5,000` | `O(n^2)` | 2D DP, simple pairs comparison, insertion sort |
| `n <= 10^5` – `10^6` | `O(n log n)` or `O(n)` | Sorting, binary search, heap, sliding window, prefix sum, monotonic stack, Dijkstra |
| `n >= 10^8` | `O(log n)` or `O(1)` | Binary search on answer, math, bit manipulation |

## 2. Space Complexity Rules
- **Count auxiliary space** (extra memory beyond input), unless asked for total space.
- **Recursion call stack counts!** DFS on a skewed tree of `n` nodes is `O(n)` space (and risks `StackOverflowError` in Java when depth > ~5,000–10,000).
- **Hidden string/slice costs:** `s.substring(i, j)` in JDK 7+ copies characters (`O(len)` time & space), unlike `O(1)` index pointers!

## 3. Amortized Complexity Intuition
`ArrayList.add()` is `O(n)` when resizing by 1.5×, yet `O(1)` **amortized** across `n` appends because total copied elements form a geometric series bounded by `O(n)`. Same principle powers **monotonic stack** (each element pushed once, popped at most once → `O(n)` total) and **sliding window**.

## 4. Common Complexity Mistakes
- Saying `HashMap` lookup is *"always `O(1)` guaranteed"* — it is `O(1)` **average**, `O(log k)` per treeified bucket worst-case in JDK 8+.
- Forgetting `Arrays.sort(int[])` in Java uses **Dual-Pivot Quicksort** (`O(n log n)` average, `O(n^2)` adversarial rare case, `O(log n)` stack), while `Arrays.sort(Object[])` / `Collections.sort` uses **TimSort** (stable, `O(n log n)` worst-case, `O(n)` space).
- Calling `list.contains()` inside a `for` loop (`O(n^2)`) instead of using a `HashSet` (`O(n)`).
