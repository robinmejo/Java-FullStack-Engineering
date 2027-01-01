# Complexity Analysis

## Asymptotic Notation

- `O(f(n))`: upper growth bound used for worst-case analysis.
- `Ω(f(n))`: lower growth bound.
- `Θ(f(n))`: tight asymptotic growth bound.

Ignore constant factors when comparing asymptotic growth, but remember they matter for real workloads.

## Common Growth Rates

| Growth | Example |
|---|---|
| O(1) | Array index access |
| O(log n) | Binary search in a sorted array |
| O(n) | Single scan |
| O(n log n) | Merge sort |
| O(n²) | Compare every pair |

## Space Complexity

State whether you count input storage. Auxiliary space excludes input unless explicitly stated. Recursive depth consumes stack space.

## Amortized Analysis

Dynamic-array append is amortized O(1): occasional resizing is O(n), but the average cost across many appends remains constant per operation under geometric growth.

## Count Work From Code

```java
for (int i = 0; i < n; i++) {
    for (int j = i + 1; j < n; j++) {
        compare(i, j);
    }
}
```

The inner body runs `(n - 1) + (n - 2) + ... + 1 = n(n - 1) / 2` times, so the growth is Θ(n²). The loop variables use O(1) auxiliary space.

Binary search repeatedly halves a sorted search interval:

```java
int low = 0;
int high = values.length - 1;
while (low <= high) {
    int mid = low + (high - low) / 2;
    if (values[mid] == target) return mid;
    if (values[mid] < target) low = mid + 1;
    else high = mid - 1;
}
return -1;
```

There are at most about `log2(n)` halvings, hence O(log n) time and O(1) auxiliary space. The midpoint expression avoids overflow from `(low + high) / 2`.

## Exercise

For each loop or recursion in a chosen solution, count operations and derive time and auxiliary space. Test your result on increasing input sizes; measurements can reveal constants but do not replace proof.
