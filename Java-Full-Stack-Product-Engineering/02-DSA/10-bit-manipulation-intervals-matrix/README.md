# Bit Manipulation, Intervals & Matrix Problems

## 1. Bit Manipulation Essentials
| Trick | Expression | Use Case |
|---|---|---|
| Check odd/even | `(x & 1) == 1` | Fast parity check |
| Cancel duplicate pairs | `a ^ a == 0`, `a ^ 0 == a` | **Single Number** (`O(n)` time, `O(1)` space!) |
| Clear lowest set bit (Brian Kernighan) | `x &= (x - 1)` | Count set bits, power-of-two check (`x > 0 && (x & (x - 1)) == 0`) |
| Lowest set bit isolated | `x & -x` | Fenwick tree (BIT) jumps |
| Power-of-two modulo | `hash & (cap - 1)` | `HashMap` bucket indexing! |

---

## 2. Interval Patterns (Always Sort First!)
1. **Merge Overlapping Intervals:** Sort by `start` ascending (`Integer.compare(a[0], b[0])`). Extend `cur[1] = Math.max(cur[1], next[1])` when `next[0] <= cur[1]`.
2. **Minimum Meeting Rooms Needed:** Either **Min-Heap of end times** OR **Sweep Line** (separate sorted `starts[]` and `ends[]` two-pointer scan — `O(n log n)` time, clean & fast!).
3. **Edge case:** Touching intervals `[1, 4]` and `[4, 5]` — clarify whether endpoints touching counts as overlap!

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.List;

public class MergeIntervals {
    public static int[][] merge(int[][] intervals) {
        if (intervals.length <= 1) return intervals;
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        List<int[]> merged = new ArrayList<>();
        int[] cur = intervals[0].clone();
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] <= cur[1]) {
                cur[1] = Math.max(cur[1], intervals[i][1]);
            } else {
                merged.add(cur);
                cur = intervals[i].clone();
            }
        }
        merged.add(cur);
        return merged.toArray(new int[0][]);
    }
}
```

---

## 3. Matrix Patterns
- **4-direction BFS/DFS template:** `int[][] DIRS = {{1,0},{-1,0},{0,1},{0,-1}};`
- **Rotate 90° Clockwise In-Place:** Transpose (`swap(m[i][j], m[j][i])` for `j > i`) → reverse each row!
- **Search 2D Matrix (sorted globally):** Treat as flattened 1D array (`row = mid / cols`, `col = mid % cols`) → `O(log(m * n))`.
- **Search 2D Matrix II (row & col sorted independently):** Start at **top-right corner** (`r=0, c=cols-1`) — move left if `> target`, down if `< target` → `O(m + n)`.
- **Spiral Matrix:** Maintain shrinking boundaries `top`, `bottom`, `left`, `right` with explicit `if (top <= bottom)` / `if (left <= right)` guards before reverse passes!
