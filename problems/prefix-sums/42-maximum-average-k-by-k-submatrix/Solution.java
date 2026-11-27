class Solution {
    public double maxAverageSubmatrix(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        long best = Long.MIN_VALUE;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (s > best) {
                    best = s;
                }
            }
        }
        return (double) best / ((long) k * k);
    }
}
