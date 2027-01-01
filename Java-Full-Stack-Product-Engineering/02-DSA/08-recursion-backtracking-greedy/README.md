# Recursion, Backtracking & Greedy Algorithms

![Backtracking Decision Tree](../../assets/dsa/recursion-backtracking-tree.svg)

---

## 1. Backtracking Template (Choose · Explore · Unchoose)
Use when constraints are small (`n <= 15–20`) and the problem asks for **all valid subsets / permutations / combinations / board placements**.

```java
import java.util.ArrayList;
import java.util.List;

public class SubsetsBacktracking {
    public static List<List<Integer>> subsets(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        backtrack(nums, 0, new ArrayList<>(), res);
        return res;
    }

    private static void backtrack(int[] nums, int idx, List<Integer> path, List<List<Integer>> res) {
        res.add(new ArrayList<>(path)); // MUST copy!
        for (int i = idx; i < nums.length; i++) {
            path.add(nums[i]);          // choose
            backtrack(nums, i + 1, path, res); // explore
            path.remove(path.size() - 1);      // unchoose (undo!)
        }
    }
}
```
- **Duplicate pruning (Subsets II / Combination Sum II):** Sort `nums` first, then skip siblings: `if (i > idx && nums[i] == nums[i - 1]) continue;`.
- **Complexity:** `O(n * 2^n)` time (copying each subset), `O(n)` recursion depth.
- **Variations:** Permutations (track `boolean[] used`), N-Queens (track cols, `row - col + n`, `row + col`), Word Search (grid DFS + temporary mark/restore).

---

## 2. Greedy Algorithms (Locally Optimal → Globally Optimal *Only When Proven!*)
- **When greedy works:** Activity Selection / Non-overlapping intervals (sort by **end time**!), Jump Game (`farthest = max(farthest, i + nums[i])`), Gas Station, Huffman Coding, Kruskal/Prim MST.
- **When greedy FAILS (use DP instead!):** Coin Change with arbitrary coins (`coins = [1, 3, 4], amount = 6` → greedy picks `4+1+1` = 3 coins; optimal DP picks `3+3` = **2 coins**!), 0/1 Knapsack.
- **Interview rule:** Always spend 30 seconds trying to construct a **counterexample** to break your greedy guess before coding it!
