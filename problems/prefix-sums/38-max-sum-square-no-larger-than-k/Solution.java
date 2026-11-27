class Solution {
    public int maxSumSquareSubmatrix(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int best = Integer.MIN_VALUE;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int maxS = Math.min(m - r, n - c);
                for (int s = 1; s <= maxS; s++) {
                    int sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c];
                    if (sq <= k && sq > best) {
                        best = sq;
                    }
                }
            }
        }
        return best;
    }
}
