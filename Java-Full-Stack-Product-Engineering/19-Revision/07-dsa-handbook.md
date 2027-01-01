# DSA Pattern Quick Revision

| Concept / Rule | Key Takeaway (Cover & Recall Aloud!) |
|---|---|
| **Subarray sum w/ negatives** | Prefix sum + `HashMap` seeded with `(0, 1)`. |
| **Positive subarray / unique window** | Two pointers / Sliding window (`O(n)`). |
| **Monotonic answer (`F…F T…T`)** | Binary search on answer (`lo + (hi - lo)/2`). |
| **Next greater / Histogram** | Monotonic Stack (`ArrayDeque`). |
| **Top-K largest** | Size-`k` MIN-heap (`O(n log k)`). |
| **Shortest path** | BFS (unweighted) · Dijkstra (non-neg weights) · Bellman-Ford (neg edges). |
| **Greedy trap** | Always test counterexample (e.g., Coin Change `[1,3,4], target=6`)! |

- **Deep Dive Reference:** [Open Full Domain Guide](../02-DSA/README.md)
- **Self-Check:** Explain each row aloud in 30–60 seconds without looking back; mark weak rows in [GAP-ANALYSIS.md](../GAP-ANALYSIS.md).
