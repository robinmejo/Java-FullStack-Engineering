# Dynamic Programming

## Recognition

Dynamic programming is useful when a problem has overlapping subproblems and optimal substructure. First define a state that captures all information needed for the remaining decision.

## Derivation Workflow

1. Define state in words.
2. Define base cases.
3. Write transition from smaller states.
4. Choose evaluation order.
5. Determine answer location.
6. Analyze time and memory.
7. Reduce memory only after correctness is clear.

## Example: Fibonacci

`dp[i] = dp[i - 1] + dp[i - 2]`, with `dp[0] = 0`, `dp[1] = 1`. Bottom-up time is O(n); storing all states is O(n) space, or O(1) with two rolling values.

```java
static long waysToClimb(int steps) {
    if (steps < 0) throw new IllegalArgumentException("steps must be non-negative");
    long twoBack = 1;
    long oneBack = 1;
    for (int step = 2; step <= steps; step++) {
        long current = Math.addExact(oneBack, twoBack);
        twoBack = oneBack;
        oneBack = current;
    }
    return oneBack;
}
```

This counts ways to reach step `n` taking one or two steps. State: `dp[n]`; base cases `dp[0]=1`, `dp[1]=1`; transition `dp[n]=dp[n-1]+dp[n-2]`. For `n=4`, values are `1, 1, 2, 3, 5`. Time is O(n), auxiliary space O(1). `Math.addExact` makes long overflow explicit rather than silently wrapping.

## Common Mistakes

- State omits a constraint needed by future decisions.
- Base case does not match the recurrence.
- Confusing subsequence and substring.
- Updating a one-dimensional array in the wrong direction.
- Returning a locally optimal choice without proof.

## Exercises

1. Climbing stairs.
2. Coin change minimum count.
3. Longest increasing subsequence.
4. Grid paths with obstacles.
