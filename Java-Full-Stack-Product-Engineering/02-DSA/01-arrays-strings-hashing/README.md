# Arrays, Strings, Hashing, Prefix Sums & Difference Arrays

![Prefix Sum Pattern](../../assets/dsa/array-prefix-sum-diff.svg)

*Figure 1: Precomputing `prefix[i]` turns arbitrary range-sum queries from `O(n)` to `O(1)`.*

---

## Pattern: Subarray Sum Equals `K` (Prefix Sum + `HashMap`)

1. **Concept:** Track running cumulative sum `sum`. Any subarray `(j, i]` sums to `k` iff `prefix[i] - prefix[j] == k`, i.e., `prefix[j] == sum - k`.
2. **Where useful:** Counting/finding contiguous subarrays summing to `k` **when negatives or zeros exist** (where sliding window fails!), transaction balance anomalies, log window metrics.
3. **Simple example:** `nums = [1, 2, -1, 2], k = 3` → subarrays `[1, 2]` and `[2, -1, 2]` → count = `2`.
4. **Brute force:** Try all `(start, end)` pairs, summing each subarray.
5. **Limitations & Bottleneck:** `O(n²)` (or `O(n³)` without running sum) repeatedly recomputes overlapping subarray sums.
6. **Optimized approach:** One pass with `Map<Long, Integer> freq`, seeded with **`freq.put(0L, 1)`** (handles subarrays starting at index `0`!).
7. **Java implementations (Brute Force + Optimized):**
```java
import java.util.HashMap;
import java.util.Map;

public class SubarraySumK {
    // Brute force: O(n^2) time, O(1) space
    public static int countBrute(int[] nums, int k) {
        int count = 0;
        for (int i = 0; i < nums.length; i++) {
            long sum = 0;
            for (int j = i; j < nums.length; j++) {
                sum += nums[j];
                if (sum == k) count++;
            }
        }
        return count;
    }

    // Optimized: O(n) time, O(n) space
    public static int countOptimized(int[] nums, int k) {
        Map<Long, Integer> prefixFreq = new HashMap<>();
        prefixFreq.put(0L, 1); // empty prefix before index 0
        long prefix = 0;
        int count = 0;
        for (int x : nums) {
            prefix += x;
            count += prefixFreq.getOrDefault(prefix - k, 0);
            prefixFreq.merge(prefix, 1, Integer::sum);
        }
        return count;
    }
}
```
8. **Dry run (`nums = [1, 2, -1, 2], k = 3`):**
| `x` | `prefix` | `prefix - k` | Found in Map? | `count` | Map After |
|---:|---:|---:|---:|---:|---|
| init | 0 | — | — | 0 | `{0:1}` |
| 1 | 1 | -2 | 0 | 0 | `{0:1, 1:1}` |
| 2 | 3 | 0 | 1 | **1** | `{0:1, 1:1, 3:1}` |
| -1 | 2 | -1 | 0 | 1 | `{0:1, 1:1, 2:1, 3:1}` |
| 2 | 4 | 1 | 1 | **2** | `{0:1, 1:1, 2:1, 3:1, 4:1}` |
9. **Complexity:** Time `O(n)` average; Space `O(n)`.
10. **Edge cases:** `k = 0`, all zeros (`[0,0,0]`, answer `6`!), negatives, 32-bit `int` sum overflow (hence `long prefix`).
11. **Variations:** Longest subarray with sum `k` (store *first* index instead of count!); subarray sum divisible by `k` (store `((prefix % k) + k) % k`!).
12. **Interview follow-up:** *"What if `nums` has only positive numbers?"* → Switch to **Sliding Window** for **`O(1)` space**!

---

## Difference Array (Range Update in `O(1)`)
To add `+val` to every index in `[l, r]` across `q` updates on an array of size `n`:
- Brute force: `O(q * n)`.
- Optimized: `diff[l] += val; if (r + 1 < n) diff[r + 1] -= val;` — then take one prefix sum pass at the end in **`O(q + n)`**!
- Used in: Flight bookings, calendar room occupancy, peak API load intervals.

## Core Hashing & String Patterns Summary
- **Two Sum:** `HashMap<value, index>` — single-pass check `target - nums[i]` *before* inserting `nums[i]` (prevents using same element twice).
- **Group Anagrams:** Canonical key = `int[26]` char count signature (avoids `O(k log k)` sorting!).
- **Product of Array Except Self:** Prefix products left→right × suffix products right→left (`O(n)` time, `O(1)` extra space, no division!).
