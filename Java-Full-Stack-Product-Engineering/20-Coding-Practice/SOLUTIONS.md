# Coding Practice Solutions

**Stop here until you have attempted the matching workbook exercise.** Keep your own approach and failed tests before comparing.

## Exercise A: Pair With Target Sum

### 1. Problem and assumptions

Return two distinct indices whose values sum to the target. The workbook guarantees exactly one answer and allows negative and duplicate values. The input remains unchanged.

### 2. Clarifying questions

If exactly one answer were not guaranteed, choose an explicit contract: return an optional result, return all pairs, or throw a domain exception. Do not silently return arbitrary indices. Here, the guarantee means one pair can be returned immediately.

### 3. Brute-force approach

For every index `i`, test each later index `j`. Testing only `j > i` ensures the same element is not reused.

```java
static int[] twoSumBruteForce(int[] numbers, int target) {
    for (int i = 0; i < numbers.length; i++) {
        for (int j = i + 1; j < numbers.length; j++) {
            if ((long) numbers[i] + numbers[j] == target) {
                return new int[] {i, j};
            }
        }
    }
    throw new IllegalArgumentException("No pair sums to target");
}
```

The workbook's contract promises an answer. Throwing for violated preconditions makes contract violations visible.

**Dry run:** `[4, 7, 1, 9]`, target `8`.

| i | j | Values | Sum | Action |
|---:|---:|---|---:|---|
| 0 | 1 | 4, 7 | 11 | continue |
| 0 | 2 | 4, 1 | 5 | continue |
| 0 | 3 | 4, 9 | 13 | continue |
| 1 | 2 | 7, 1 | 8 | return `[1, 2]` |

Worst-case time is O(n²); auxiliary space is O(1), excluding the returned pair.

### 4. Optimization

For current value `x`, the needed prior value is `target - x`. Maintain a map from each previously seen value to its index. Query before inserting the current element, so one element cannot match itself.

### 5. Optimized Java implementation

```java
static int[] twoSum(int[] numbers, int target) {
    Map<Long, Integer> indexByValue = new HashMap<>();

    for (int i = 0; i < numbers.length; i++) {
        long complement = (long) target - numbers[i];
        Integer matchingIndex = indexByValue.get(complement);
        if (matchingIndex != null) {
            return new int[] {matchingIndex, i};
        }
        indexByValue.put((long) numbers[i], i);
    }

    throw new IllegalArgumentException("No pair sums to target");
}
```

### 6. Line-by-line intent

- `indexByValue` remembers only earlier elements and their positions.
- `i` visits each input element once.
- `complement` computes the value needed to reach the target.
- `get` looks for that value among prior elements.
- The `!= null` check is safe because every stored index is non-null and indices are non-negative.
- Returning `[matchingIndex, i]` uses two distinct positions.
- Inserting after lookup lets `[3, 3]` match the first `3` when processing the second.
- The final exception indicates the promised input contract was violated.

### 7. Optimized dry run

Input `[4, 7, 1, 9]`, target `8`:

| i | value | complement | map before lookup | result |
|---:|---:|---:|---|---|
| 0 | 4 | 4 | `{}` | not found; store `4 -> 0` |
| 1 | 7 | 1 | `{4 -> 0}` | not found; store `7 -> 1` |
| 2 | 1 | 7 | `{4 -> 0, 7 -> 1}` | found at 1; return `[1, 2]` |

### 8. Complexity and edge cases

- Expected time: O(n), assuming expected O(1) map operations.
- Auxiliary space: O(n).
- Duplicate case `[3, 3]`, target `6`: first `3` is stored; second finds it.
- Negative numbers work because subtraction and equality are used.
- With arbitrary signed 32-bit input, the sum and complement can overflow `int`. The implementation promotes to `long` before arithmetic and stores values as `Long`.
- Empty or single-element arrays violate the stated minimum length; validate if the public API accepts untrusted input.

### 9. Tests

```java
assertArrayEquals(new int[] {1, 2},
    twoSum(new int[] {4, 7, 1, 9}, 8));
assertArrayEquals(new int[] {0, 1},
    twoSum(new int[] {3, 3}, 6));
assertArrayEquals(new int[] {0, 1},
    twoSum(new int[] {-5, 12, 2}, 7));
```

For a test that allows either valid index order, assert the returned indices are distinct, in range, and sum to target instead of asserting one exact ordering.

### 10. Alternatives and follow-ups

- Sort value/index pairs and use two pointers: O(n log n), but more implementation work and ordering considerations.
- If the array is already sorted and only values are requested, two pointers use O(1) auxiliary space.
- Follow-ups: return all unique pairs; return lexicographically smallest index pair; handle streaming input; handle a very large data set that does not fit memory.

### 11. Real-world use

Complement lookup appears in reconciliation, matching, and pair-selection tasks. In production, define duplicate, overflow, ordering, and no-result behavior explicitly.
