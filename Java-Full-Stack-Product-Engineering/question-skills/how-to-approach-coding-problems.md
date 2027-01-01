# How to Approach Coding Problems (14-Step Method)

> Product-company interviewers rarely reward memorizing 500 LeetCode answers. They reward **structured reasoning, clean trade-offs, bug-free Java implementation, and calm debugging**.

---

## The 14-Step Problem-Solving Workflow

| Step | Action | What to Say / Write |
|---|---|---|
| **1. Understand** | Restate the problem in your own words. | *"So given an array of daily temperatures, for each day I return how many days until a warmer day, or 0 if none."* |
| **2. Inputs & Outputs** | Pin exact types and return shape. | `int[]` → `int[]` (same length). |
| **3. Examine Constraints** | Check `n`, value range, memory/time target. | `n <= 10^5` rules out `O(n^2)`; hints at `O(n)` or `O(n log n)`. |
| **4. Spot Missing Info** | Identify unstated assumptions. | Ties (`>` vs `>=`), empty input, duplicates, negatives. |
| **5. Ask Clarifying Questions** | Ask 2–4 concise high-leverage questions. | See [how-to-clarify-requirements.md](how-to-clarify-requirements.md). |
| **6. Examples & Edge Cases** | Trace normal + edge cases by hand. | `[]`, `[30]`, `[30, 30, 30]`, strictly increasing, strictly decreasing. |
| **7. Brute Force** | State the simplest correct approach first. | Nested loops: `O(n^2)` time, `O(1)` extra space. |
| **8. Identify Bottleneck** | Name the repeated/wasted work. | *"We re-scan future days repeatedly for every index."* |
| **9. Select Data Structure / Pattern** | Match bottleneck to pattern. | *"Next greater element"* → **Monotonic decreasing stack**. |
| **10. Optimize** | Design optimal algorithm & invariants. | Maintain indices of unresolved days in decreasing temperature order. |
| **11. Analyze Complexity** | Prove time & space honestly. | Each index pushed once & popped at most once → `O(n)` time, `O(n)` space. |
| **12. Write Clean Java Code** | Clear variable names, guard clauses, no hacks. | Use `ArrayDeque<Integer>` (never legacy `Stack`). |
| **13. Test & Debug** | Hand-trace line by line on 1 normal + 2 edge cases. | Build a compact state table (`i`, `temp`, `stack`, `ans`). |
| **14. Explain Clearly** | Summarize approach, trade-offs & follow-ups. | *"What if input streams live? What if we want previous greater?"* |

---

## Quick Pattern-Recognition Cheat Table

| Clue in Problem Statement | First Pattern to Consider |
|---|---|
| Contiguous subarray/substring, positive values, max/min/count | Sliding Window / Two Pointers |
| Contiguous subarray sum with **negatives** or exact `k` | Prefix Sum + `HashMap` |
| Sorted array or monotonic answer space (*"min capacity to ship in D days"*) | Binary Search (index or answer) |
| Next/previous greater or smaller element, histogram/water | Monotonic Stack |
| Top K, K-way merge, running median | Heap (`PriorityQueue`) |
| Shortest path, unweighted graph/grid | BFS |
| Shortest path, non-negative weights | Dijkstra (`PriorityQueue`) |
| Dependencies / build order / cycle detection in DAG | Topological Sort (Kahn's BFS / DFS) |
| Dynamic connectivity / components | Disjoint Set Union (Union-Find) |
| All subsets / permutations / combinations | Backtracking |
| Optimal substructure + overlapping subproblems | Dynamic Programming |
| Overlapping meetings / bookings | Sort by start/end + Intervals merge / sweep line |
| Prefix lookup / dictionary autocomplete | Trie |
