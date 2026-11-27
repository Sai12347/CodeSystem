class Solution {
    public int countDominoTilings(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] g;
        if (m < n) {
            g = new int[n][m];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) g[c][r] = grid[r][c];
            }
            int tmp = m; m = n; n = tmp;
        } else {
            g = grid;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int[] ndp = new int[size];
                int bitC = 1 << c;
                int bitNext = 1 << (c + 1);
                boolean blocked = g[r][c] == 1;
                boolean canHoriz = (c + 1 < n) && (g[r][c + 1] == 0);
                boolean canVert = (r + 1 < m) && (g[r + 1][c] == 0);
                for (int mask = 0; mask < size; mask++) {
                    int ways = dp[mask];
                    if (ways == 0) continue;
                    if (blocked) {
                        if ((mask & bitC) == 0) ndp[mask] += ways;
                    } else if ((mask & bitC) != 0) {
                        ndp[mask ^ bitC] += ways;
                    } else {
                        if (canHoriz && (mask & bitNext) == 0) ndp[mask | bitNext] += ways;
                        if (canVert) ndp[mask | bitC] += ways;
                    }
                }
                dp = ndp;
            }
        }
        return dp[0];
    }
}
