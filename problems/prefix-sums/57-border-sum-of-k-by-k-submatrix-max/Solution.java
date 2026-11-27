class Solution {
    public long maxBorderSumKByK(int[][] grid, int k) {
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
        for (int r = 0; r <= m - k; r++) {
            for (int c = 0; c <= n - k; c++) {
                long s = rect(pref, r, c, r + k - 1, c + k - 1);
                if (k >= 3) {
                    s -= rect(pref, r + 1, c + 1, r + k - 2, c + k - 2);
                }
                if (s > best) {
                    best = s;
                }
            }
        }
        return best;
    }
    private long rect(long[][] pref, int r1, int c1, int r2, int c2) {
        return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
    }
}
