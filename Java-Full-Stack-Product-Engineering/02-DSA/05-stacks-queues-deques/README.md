# Stacks, Queues, Deques, Monotonic Stack & Monotonic Queue

![Monotonic Decreasing Stack](../../assets/dsa/monotonic-stack-pattern.svg)

---

## Pattern 1: Monotonic Decreasing Stack — Daily Temperatures

1. **Concept:** Maintain indices in strictly/non-increasing temperature order. When a warmer temperature arrives, pop all cooler unresolved days and record `i - prevIdx`.
2. **Brute force:** For each day `i`, scan forward until `temps[j] > temps[i]` (`O(n²)` time, `O(1)` space).
3. **Bottleneck:** Re-scanning long decreasing stretches repeatedly.
4. **Optimized Java (`ArrayDeque` — never legacy `Stack`!):**
```java
import java.util.ArrayDeque;
import java.util.Deque;

public class DailyTemperatures {
    public static int[] waitDays(int[] temps) {
        int n = temps.length;
        int[] ans = new int[n];
        Deque<Integer> stack = new ArrayDeque<>(); // indices, decreasing temps
        for (int i = 0; i < n; i++) {
            while (!stack.isEmpty() && temps[i] > temps[stack.peek()]) {
                int prev = stack.pop();
                ans[prev] = i - prev;
            }
            stack.push(i);
        }
        return ans;
    }
}
```
5. **Dry run (`[73, 74, 75, 71, 69, 72]`):**
   - `i=0 (73)`: stack `[0]`
   - `i=1 (74)`: pop `0` → `ans[0]=1`; stack `[1]`
   - `i=2 (75)`: pop `1` → `ans[1]=1`; stack `[2]`
   - `i=3 (71)`: stack `[2, 3]`
   - `i=4 (69)`: stack `[2, 3, 4]`
   - `i=5 (72)`: pop `4` → `ans[4]=1`; pop `3` → `ans[3]=2`; stop at `2` (`75 >= 72`); stack `[2, 5]`
   - Result: `[1, 1, 0, 2, 1, 0]`.
6. **Complexity:** Time **`O(n)`** (each index pushed & popped ≤ 1×), Space `O(n)`.
7. **Edge cases:** Equal temps (strict `>` vs `>=`), strictly decreasing (all `0`s), empty array.
8. **Variations:** Next Greater Element I/II (circular → iterate `2*n`), Largest Rectangle in Histogram (monotonic increasing stack!), Stock Span, Valid Parentheses, Min Stack (`O(1)` getMin).

---

## Pattern 2: Monotonic Deque — Sliding Window Maximum (`O(n)`)
- Brute force: scan window of size `k` per index → `O(n * k)`.
- Heap: `O(n log k)` (lazy deletion).
- **Monotonic Decreasing `ArrayDeque<Integer>`:**
  1. Drop front index if out of window (`dq.peekFirst() <= i - k`).
  2. Drop back indices while `nums[dq.peekLast()] <= nums[i]` (they can never win!).
  3. Add `i` to back; once `i >= k - 1`, front is the window max (`nums[dq.peekFirst()]`).
  - **Time: `O(n)`**, **Space: `O(k)`**.
