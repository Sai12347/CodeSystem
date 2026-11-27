class Solution {
    public int countSquaresWithSumK(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int maxS = Math.min(m - r, n - c);
                for (int s = 1; s <= maxS; s++) {
                    long sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c];
                    if (sq == k) {
                        ans++;
                    }
                }
            }
        }
        return ans;
    }
}
