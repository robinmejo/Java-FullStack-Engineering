# Two Pointers

## Recognition

Use two pointers when the solution benefits from a sorted order, a left/right interval, or a fast/slow traversal.

## Sorted Pair Sum

For sorted numbers, let `left = 0` and `right = n - 1`. If the sum is too small, advance left; if too large, decrease right. Each move discards values that cannot match. Complexity is O(n) time and O(1) auxiliary space.

## Correctness Invariant

At each step, all candidate pairs outside the current interval have been ruled out. The pointer movement must be justified by sorted ordering; this is not safe on arbitrary unsorted data.

## Worked Example: Container With Most Water

```java
static long maxArea(int[] height) {
    int left = 0;
    int right = height.length - 1;
    long best = 0;

    while (left < right) {
        long area = (long) (right - left)
            * Math.min(height[left], height[right]);
        best = Math.max(best, area);

        if (height[left] <= height[right]) {
            left++;
        } else {
            right--;
        }
    }
    return best;
}
```

Area is width times the shorter height. If the left side is shorter, moving the right side inward only reduces width while the limiting height cannot improve beyond that left side; discard that left candidate. For heights `[1, 8, 6, 2, 5, 4, 8, 3, 7]`, the first area is `8 * min(1, 7) = 8`; later the pair at indices 1 and 8 gives `7 * min(8, 7) = 49`. The algorithm takes O(n) time and O(1) extra space.

## Variants

- Fast/slow pointers for cycle detection.
- Same-direction pointers for deduplication.
- Opposite-direction pointers for palindrome and pair problems.
- Merging two sorted sequences.

## Exercises

1. Remove duplicates from a sorted array in place.
2. Find a pair with target sum.
3. Detect a linked-list cycle.
4. Container with most water: prove why the shorter side is advanced.
