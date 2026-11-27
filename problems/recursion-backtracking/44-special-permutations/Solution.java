class Solution {
    public int specialPerm(int[] nums) {
        final int MOD = 1_000_000_007;
        int n = nums.length;
        int[] adj = new int[n];
        for (int i = 0; i < n; i++) {
            int m = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && (nums[i] % nums[j] == 0 || nums[j] % nums[i] == 0)) {
                    m |= (1 << j);
                }
            }
            adj[i] = m;
        }
        int full = (1 << n) - 1;
        int[][] dp = new int[1 << n][n];
        for (int i = 0; i < n; i++) dp[1 << i][i] = 1;
        for (int mask = 1; mask < full; mask++) {
            int rem = full ^ mask;
            for (int last = 0; last < n; last++) {
                int ways = dp[mask][last];
                if (ways == 0) continue;
                int cand = adj[last] & rem;
                while (cand != 0) {
                    int lsb = cand & -cand;
                    int nxt = Integer.numberOfTrailingZeros(lsb);
                    int nmask = mask | lsb;
                    int v = dp[nmask][nxt] + ways;
                    dp[nmask][nxt] = v >= MOD ? v - MOD : v;
                    cand ^= lsb;
                }
            }
        }
        long ans = 0;
        for (int i = 0; i < n; i++) ans += dp[full][i];
        return (int) (ans % MOD);
    }
}
