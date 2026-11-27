class Solution {
    public int minimumCoins(int[] prices) {
        int n = prices.length;
        int[] dp = new int[n + 2];
        int[] dq = new int[n + 2];
        int head = 0, tail = 0;
        dq[tail++] = n + 1;
        for (int i = n; i >= 1; i--) {
            int limit = 2 * i + 1;
            while (head < tail && dq[head] > limit) {
                head++;
            }
            dp[i] = prices[i - 1] + dp[dq[head]];
            while (head < tail && dp[dq[tail - 1]] >= dp[i]) {
                tail--;
            }
            dq[tail++] = i;
        }
        return dp[1];
    }
}
