# Binary Search Patterns, Sorting & Searching

![Binary Search on Answer Space](../../assets/dsa/binary-search-space.svg)

*Figure 1: Whenever a feasibility check `ok(x)` is monotonic (`false…false, true…true`), binary search finds the exact boundary in `O(log(range) × cost(ok))`.*

---

## Core Binary Search Templates (Zero Off-By-One Bugs)

### 1. Classic Exact Match (`lo <= hi`)
```java
public static int binarySearch(int[] nums, int target) {
    int lo = 0, hi = nums.length - 1;
    while (lo <= hi) {
        int mid = lo + (hi - lo) / 2; // overflow-safe!
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) lo = mid + 1;
        else hi = mid - 1;
    }
    return -1;
}
```

### 2. Binary Search on Answer — Capacity to Ship Packages Within `D` Days
1. **Concept:** Instead of searching an input array, search the **answer range** `[max(weights), sum(weights)]`.
2. **Brute force:** Test every capacity from `maxWeight` upward until `canShip(cap)` succeeds → `O(sum × n)`.
3. **Bottleneck:** Linearly checking capacities wastes huge work when `canShip` is monotonic.
4. **Optimized Java:**
```java
public class ShipCapacity {
    public static int minCapacity(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) {
            lo = Math.max(lo, w);
            hi += w;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (canShip(weights, days, mid)) {
                hi = mid; // keep feasible candidate
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }

    private static boolean canShip(int[] weights, int days, int capacity) {
        int usedDays = 1, load = 0;
        for (int w : weights) {
            if (load + w > capacity) {
                usedDays++;
                load = 0;
            }
            load += w;
        }
        return usedDays <= days;
    }
}
```
5. **Complexity:** Time `O(n log(sum - max))`, Space `O(1)`.
6. **Edge cases:** `days == 1` (answer = `sum`), `days == weights.length` (answer = `max`), large sums (`long` bounds if sum > `2B`).
7. **Variations:** Koko Eating Bananas, Split Array Largest Sum, Search in Rotated Sorted Array (one half is ALWAYS sorted!), First/Last occurrence (`lower_bound`/`upper_bound`), Peak Element.

---

## Sorting Algorithms Cheat Sheet

| Algorithm | Avg Time | Worst Time | Space | Stable? | Key Note |
|---|---|---|---|---|---|
| **Merge Sort** | `O(n log n)` | `O(n log n)` | `O(n)` | Yes | Great for linked lists & external sort |
| **Quick Sort** | `O(n log n)` | `O(n²)` | `O(log n)` | No | Cache-friendly; JDK uses Dual-Pivot for primitives |
| **TimSort** (JDK Object sort) | `O(n log n)` | `O(n log n)` | `O(n)` | Yes | Exploits partially sorted runs |
| **Heap Sort** | `O(n log n)` | `O(n log n)` | `O(1)` | No | Guaranteed worst-case `O(1)` space |
| **Counting / Radix** | `O(n + k)` | `O(n + k)` | `O(k)` | Yes | Non-comparison; small integer keys only |
