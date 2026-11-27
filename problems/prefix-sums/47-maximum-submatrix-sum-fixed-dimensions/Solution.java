class Solution {
    public long maxFixedSubmatrixSum(int[][] grid, int r, int c) {
        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long best = Long.MIN_VALUE;
        for (int i = r; i <= m; i++) {
            for (int j = c; j <= n; j++) {
                long cur = pref[i][j] - pref[i - r][j] - pref[i][j - c] + pref[i - r][j - c];
                if (cur > best) {
                    best = cur;
                }
            }
        }
        return best;
    }
}
