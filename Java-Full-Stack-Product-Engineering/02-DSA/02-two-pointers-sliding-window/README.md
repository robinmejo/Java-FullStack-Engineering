# Two Pointers & Sliding Window

![Two Pointers Converging](../../assets/dsa/two-pointers-pattern.svg)

![Sliding Window Dynamic Invariant](../../assets/dsa/sliding-window-pattern.svg)

---

## Pattern 1: Two Pointers — Container / Sorted Two-Sum

1. **Concept:** Use two indices moving monotonically (`L++`, `R--`) to eliminate `O(n²)` redundant comparisons.
2. **Where useful:** Sorted pair/triplet sum (`2Sum II`, `3Sum`), palindrome check, in-place deduplication, container with most water, trapping rain water.
3. **Brute force:** Nested loop over all `(i, j)` pairs (`O(n²)` time, `O(1)` space).
4. **Bottleneck:** Checking pairs whose sum is provably too small/large even if we shifted the other end.
5. **Optimized (Sorted Two Sum):**
```java
public class TwoSumSorted {
    public static int[] findPair(int[] sorted, int target) {
        int l = 0, r = sorted.length - 1;
        while (l < r) {
            long sum = (long) sorted[l] + sorted[r];
            if (sum == target) return new int[]{l, r};
            if (sum < target) l++;
            else r--;
        }
        return new int[]{-1, -1};
    }
}
```
6. **Dry run (`[1, 3, 4, 6, 8, 10, 14], target = 13`):** `(1,14)=15>13 → r--` · `(1,10)=11<13 → l++` · `(3,10)=13 ✓`.
7. **Complexity:** Time `O(n)`, Space `O(1)`.
8. **Edge cases:** Duplicate values, negative numbers, integer overflow (`(long)` cast), no matching pair.
9. **Variations:** `3Sum` (sort + fix `i` + two pointers skipping duplicates → `O(n²)`), Trapping Rain Water (`O(n)` time, `O(1)` space tracking `leftMax`/`rightMax`).

---

## Pattern 2: Variable Sliding Window — Longest Substring Without Repeating Characters

1. **Concept:** Maintain a valid contiguous window `[l..r]`. Expand `r` each step; when duplicate enters, advance `l` past the previous occurrence.
2. **Brute force:** Check every substring `[i..j]` for uniqueness (`O(n³)` naive, `O(n²)` with `HashSet`).
3. **Bottleneck:** Restarting `r` back at `i + 1` throws away already-verified unique characters!
4. **Optimized (Last-Seen Index Jump):**
```java
import java.util.HashMap;
import java.util.Map;

public class LongestUniqueSubstring {
    public static int lengthOfLongest(String s) {
        Map<Character, Integer> lastSeen = new HashMap<>();
        int best = 0;
        int left = 0;
        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            Integer prev = lastSeen.get(ch);
            if (prev != null && prev >= left) { // CRITICAL: never move left backward!
                left = prev + 1;
            }
            lastSeen.put(ch, right);
            best = Math.max(best, right - left + 1);
        }
        return best;
    }
}
```
5. **Dry run (`s = "abcbdeaf"`):**
| `right` | `ch` | `prev` | `left` | Window | `best` |
|---:|---|---:|---:|---|---:|
| 0 | `a` | — | 0 | `"a"` | 1 |
| 1 | `b` | — | 0 | `"ab"` | 2 |
| 2 | `c` | — | 0 | `"abc"` | 3 |
| 3 | `b` | 1 (`>=0`) | **2** | `"cb"` | 3 |
| 4 | `d` | — | 2 | `"cbd"` | 3 |
| 5 | `e` | — | 2 | `"cbde"` | **4** |
| 6 | `a` | 0 (`<2` ignore!) | 2 | `"cbdea"` | **5** |
| 7 | `f` | — | 2 | `"cbdeaf"` | **6** |
6. **Common mistake:** Forgetting `&& prev >= left`! On `"abba"`, seeing the second `'a'` at index 3 would jump `left` *backward* to 1, wrongly including the duplicate `'b'`.
7. **Variations:** Minimum Window Substring (expand until valid, shrink to minimize!), Longest Repeating Character Replacement, At Most `K` Distinct Characters (`exactly(k) = atMost(k) - atMost(k-1)`!).
8. **Follow-up:** What if the string is strictly ASCII? Replace `HashMap` with `int[128]` filled with `-1` for zero boxing and faster cache access!
