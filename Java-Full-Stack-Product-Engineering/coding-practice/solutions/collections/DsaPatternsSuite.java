import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Comparator;
import java.util.Deque;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

public class DsaPatternsSuite {

    static int subarraySumK(int[] nums, int k) {
        Map<Long, Integer> freq = new HashMap<>();
        freq.put(0L, 1);
        long prefix = 0;
        int count = 0;
        for (int x : nums) {
            prefix += x;
            count += freq.getOrDefault(prefix - k, 0);
            freq.merge(prefix, 1, Integer::sum);
        }
        return count;
    }

    static int longestUniqueSubstring(String s) {
        Map<Character, Integer> last = new HashMap<>();
        int left = 0, best = 0;
        for (int r = 0; r < s.length(); r++) {
            char ch = s.charAt(r);
            Integer prev = last.get(ch);
            if (prev != null && prev >= left) left = prev + 1;
            last.put(ch, r);
            best = Math.max(best, r - left + 1);
        }
        return best;
    }

    static int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) { lo = Math.max(lo, w); hi += w; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int used = 1, load = 0;
            for (int w : weights) {
                if (load + w > mid) { used++; load = 0; }
                load += w;
            }
            if (used <= days) hi = mid; else lo = mid + 1;
        }
        return lo;
    }

    static int[] dailyTemperatures(int[] temps) {
        int[] ans = new int[temps.length];
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = 0; i < temps.length; i++) {
            while (!stack.isEmpty() && temps[i] > temps[stack.peek()]) {
                int p = stack.pop();
                ans[p] = i - p;
            }
            stack.push(i);
        }
        return ans;
    }

    static int coinChange(int[] coins, int amount) {
        int inf = amount + 1;
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, inf);
        dp[0] = 0;
        for (int a = 1; a <= amount; a++) {
            for (int c : coins) {
                if (c <= a) dp[a] = Math.min(dp[a], dp[a - c] + 1);
            }
        }
        return dp[amount] > amount ? -1 : dp[amount];
    }

    static int[][] mergeIntervals(int[][] intervals) {
        if (intervals.length <= 1) return intervals;
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        List<int[]> out = new ArrayList<>();
        int[] cur = intervals[0].clone();
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] <= cur[1]) cur[1] = Math.max(cur[1], intervals[i][1]);
            else { out.add(cur); cur = intervals[i].clone(); }
        }
        out.add(cur);
        return out.toArray(new int[0][]);
    }

    public static void main(String[] args) {
        if (subarraySumK(new int[]{1, 2, -1, 2}, 3) != 2) throw new AssertionError("subarraySumK");
        if (subarraySumK(new int[]{0, 0, 0}, 0) != 6) throw new AssertionError("subarraySumK zeros");
        if (longestUniqueSubstring("abba") != 2) throw new AssertionError("abba edge case");
        if (longestUniqueSubstring("abcbdeaf") != 6) throw new AssertionError("abcbdeaf");
        if (shipWithinDays(new int[]{1,2,3,4,5,6,7,8,9,10}, 5) != 15) throw new AssertionError("shipWithinDays");
        if (!Arrays.equals(new int[]{1,1,0,2,1,0}, dailyTemperatures(new int[]{73,74,75,71,69,72}))) throw new AssertionError("dailyTemps");
        if (coinChange(new int[]{1,3,4}, 6) != 2) throw new AssertionError("coinChange greedy trap");
        if (coinChange(new int[]{2}, 3) != -1) throw new AssertionError("coinChange impossible");
        int[][] merged = mergeIntervals(new int[][]{{1,3},{2,6},{8,10},{15,18}});
        if (!Arrays.deepEquals(new int[][]{{1,6},{8,10},{15,18}}, merged)) throw new AssertionError("mergeIntervals");
        System.out.println("DsaPatternsSuite: ALL 9 ASSERTIONS PASSED");
    }
}
