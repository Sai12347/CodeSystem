class Solution {
    public long minCostJump(int[] cost, int k) {
        int n = cost.length;
        long[] dp = new long[n];
        dp[0] = cost[0];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        dq[tail++] = 0;
        for (int i = 1; i < n; i++) {
            while (dq[head] < i - k) {
                head++;
            }
            dp[i] = dp[dq[head]] + cost[i];
            while (head < tail && dp[dq[tail - 1]] >= dp[i]) {
                tail--;
            }
            dq[tail++] = i;
        }
        return dp[n - 1];
    }
}
