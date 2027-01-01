# Sliding Window

## Recognition

Use a sliding window for contiguous subarrays or substrings where a window can be expanded and contracted while maintaining a condition.

## Variable-Size Pattern

```text
left = 0
for each right:
    add input[right] to window state
    while window violates condition:
        remove input[left] from state
        left++
    update answer from the valid window
```

If each pointer moves at most n times, the scan is O(n), though window-state updates may affect the total.

## Example: Longest At-Most-K Distinct

Track character frequencies and distinct count. Expand right; while distinct exceeds k, remove the left character and advance left. Update best length for every valid interval.

```java
static int longestAtMostKDistinct(String text, int k) {
    if (k <= 0 || text.isEmpty()) return 0;

    Map<Character, Integer> frequency = new HashMap<>();
    int left = 0;
    int best = 0;
    for (int right = 0; right < text.length(); right++) {
        char added = text.charAt(right);
        frequency.merge(added, 1, Integer::sum);

        while (frequency.size() > k) {
            char removed = text.charAt(left++);
            int remaining = frequency.get(removed) - 1;
            if (remaining == 0) frequency.remove(removed);
            else frequency.put(removed, remaining);
        }
        best = Math.max(best, right - left + 1);
    }
    return best;
}
```

For `"eceba"` and `k = 2`, the window grows to `"ece"` (two distinct characters); adding `b` forces the left edge forward until the window is valid again. Each index moves at most once, so expected time is O(n) and space is O(k) distinct characters. Java `char` represents UTF-16 code units; use code points if the specification counts Unicode code points.

## Common Mistake

The pattern does not apply to every subarray problem. For sums with negative values, expanding and shrinking may not be monotonic; use prefix sums or another approach.

## Exercises

1. Maximum sum of a fixed-size window.
2. Longest substring without repeating characters.
3. Minimum window containing all target characters.
4. Explain when a negative input breaks a sum-window strategy.
