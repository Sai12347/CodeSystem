class Solution {
    public int assignBikes(int[][] workers, int[][] bikes) {
        int n = workers.length;
        int m = bikes.length;
        int[][] dist = new int[n][m];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                dist[i][j] = Math.abs(workers[i][0] - bikes[j][0]) + Math.abs(workers[i][1] - bikes[j][1]);
            }
        }
        int size = 1 << m;
        int INF = 1_000_000_000;
        int[] dp = new int[size];
        Arrays.fill(dp, INF);
        dp[0] = 0;
        int ans = INF;
        for (int mask = 0; mask < size; mask++) {
            int w = Integer.bitCount(mask);
            if (w > n || dp[mask] == INF) {
                continue;
            }
            if (w == n) {
                if (dp[mask] < ans) {
                    ans = dp[mask];
                }
                continue;
            }
            int base = dp[mask];
            for (int b = 0; b < m; b++) {
                if ((mask & (1 << b)) == 0) {
                    int nmask = mask | (1 << b);
                    int cand = base + dist[w][b];
                    if (cand < dp[nmask]) {
                        dp[nmask] = cand;
                    }
                }
            }
        }
        return ans;
    }
}
