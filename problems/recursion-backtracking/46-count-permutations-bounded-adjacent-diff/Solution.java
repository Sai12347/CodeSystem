class Solution {
    public int countBoundedPermutations(int[] nums, int k) {
        int n = nums.length;
        if (n <= 1) {
            return 1;
        }
        int[][] adj = new int[n][];
        for (int i = 0; i < n; i++) {
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && Math.abs(nums[i] - nums[j]) <= k) {
                    cnt++;
                }
            }
            adj[i] = new int[cnt];
            int p = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && Math.abs(nums[i] - nums[j]) <= k) {
                    adj[i][p++] = j;
                }
            }
        }
        int full = (1 << n) - 1;
        int[][] dp = new int[1 << n][n];
        for (int i = 0; i < n; i++) {
            dp[1 << i][i] = 1;
        }
        for (int mask = 1; mask < full; mask++) {
            for (int last = 0; last < n; last++) {
                int ways = dp[mask][last];
                if (ways == 0) {
                    continue;
                }
                for (int nxt : adj[last]) {
                    if ((mask & (1 << nxt)) == 0) {
                        dp[mask | (1 << nxt)][nxt] += ways;
                    }
                }
            }
        }
        int ans = 0;
        for (int i = 0; i < n; i++) {
            ans += dp[full][i];
        }
        return ans;
    }
}
