class Solution {
    public int countPartitions(int n, int k) {
        int[][] dp = new int[n + 1][k + 1];
        dp[0][0] = 1;
        for (int s = 1; s <= n; s++) {
            int maxParts = Math.min(s, k);
            for (int parts = 1; parts <= maxParts; parts++) {
                dp[s][parts] = dp[s - 1][parts - 1] + dp[s - parts][parts];
            }
        }
        return dp[n][k];
    }
}
