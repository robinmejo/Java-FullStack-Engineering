# Dynamic Programming

![Dynamic Programming State Transition](../../assets/dsa/dp-state-transition-table.svg)

---

## The 4-Step DP Framework (Never Guess Tables!)
1. **Define state** clearly in English: *"What does `dp[i]` or `dp[i][j]` represent?"*
2. **Write recurrence:** How does it transition from smaller solved subproblems?
3. **Set base cases:** Smallest trivial states (empty string, amount `0`, index `0`).
4. **Pick iteration order + optimize space:** Only read cells that are already computed; drop unused dimensions into rolling variables/1D arrays.

---

## Core DP Families

| Family | Classic Problems | State Idea | Space Opt |
|---|---|---|---|
| **1D Linear** | Climbing Stairs, House Robber, Decode Ways | `dp[i]` = best up to `i` | `O(1)` two vars |
| **Unbounded Knapsack** | Coin Change, Coin Change II | `dp[a]` = min coins / ways for amount `a` | `O(amount)` (`for a = coin..amount`) |
| **0/1 Knapsack** | Partition Equal Subset Sum, Target Sum | `dp[s]` = reachable sum `s` | `O(sum)` (**iterate `s` backward!**) |
| **2-String DP** | LCS, Edit Distance, Distinct Subsequences | `dp[i][j]` on prefixes `s1[0..i)`, `s2[0..j)` | `O(min(m,n))` |
| **Subsequence** | Longest Increasing Subsequence (LIS) | `O(n²)` DP or **`O(n log n)` patience sorting** | `O(n)` |
| **Grid / Interval / Tree** | Unique Paths, Burst Balloons, House Robber III | `dp[r][c]`, `dp[l][r]`, `{rob, skip}` | Varies |

## Worked Example: Coin Change (Min Coins — Brute Force → Bottom-Up DP)
```java
import java.util.Arrays;

public class CoinChange {
    // Bottom-up DP: O(amount * coins.length) time, O(amount) space
    public static int minCoins(int[] coins, int amount) {
        int inf = amount + 1; // avoids Integer.MAX_VALUE + 1 overflow!
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, inf);
        dp[0] = 0;
        for (int a = 1; a <= amount; a++) {
            for (int c : coins) {
                if (c <= a) {
                    dp[a] = Math.min(dp[a], dp[a - c] + 1);
                }
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }
}
```
- **Edge cases:** `amount = 0` → `0`; unreachable (`coins = [2], amount = 3`) → `-1`; overflow trap (`Integer.MAX_VALUE + 1` wraps negative — use `amount + 1` sentinel!).
- **Follow-up (Coin Change II — count *combinations* not permutations!):** Put `for (int c : coins)` as the **OUTER** loop and `for (int a = c; a <= amount; a++)` as the **INNER** loop so `[1,2]` and `[2,1]` aren't double-counted!
