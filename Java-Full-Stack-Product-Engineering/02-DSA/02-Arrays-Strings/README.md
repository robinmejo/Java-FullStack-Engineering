# Arrays and Strings

## Core Operations

Array indexed access is O(1); scanning is O(n); inserting into the middle is O(n). Strings are immutable Java objects, so repeated concatenation can create unnecessary allocations.

## Pattern: Prefix Sum

For `values`, define `prefix[i + 1] = prefix[i] + values[i]`. Then the sum of half-open interval `[left, right)` is `prefix[right] - prefix[left]`.

```java
long[] prefix = new long[values.length + 1];
for (int i = 0; i < values.length; i++) {
    prefix[i + 1] = prefix[i] + values[i];
}
long rangeSum = prefix[right] - prefix[left];
```

Use `long` when a sum may exceed the `int` range.

## Pattern: In-Place Two Ends

For reversal, initialize `left = 0`, `right = n - 1`; swap while `left < right`, advancing both pointers. Complexity is O(n) time and O(1) auxiliary space.

## Edge Cases

Empty and one-element inputs, duplicate values, all-negative values, overflow, Unicode code points versus UTF-16 code units, and ranges with inclusive/exclusive boundaries.

## Exercises

1. Rotate an array by k positions.
2. Find maximum subarray sum.
3. Validate a palindrome with ignored punctuation.
4. Compute range sums with prefix sums.
