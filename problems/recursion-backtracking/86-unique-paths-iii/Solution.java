class Solution {
    public int uniquePathsIII(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int sr = 0, sc = 0, need = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != -1) {
                    need++;
                    if (grid[r][c] == 1) {
                        sr = r;
                        sc = c;
                    }
                }
            }
        }
        return dfs(grid, sr, sc, need, m, n);
    }

    private int dfs(int[][] grid, int r, int c, int rem, int m, int n) {
        if (grid[r][c] == 2) return rem == 1 ? 1 : 0;
        if (rem == 1) return 0;
        int saved = grid[r][c];
        grid[r][c] = -1;
        int ans = 0;
        if (r > 0 && grid[r - 1][c] != -1) ans += dfs(grid, r - 1, c, rem - 1, m, n);
        if (r + 1 < m && grid[r + 1][c] != -1) ans += dfs(grid, r + 1, c, rem - 1, m, n);
        if (c > 0 && grid[r][c - 1] != -1) ans += dfs(grid, r, c - 1, rem - 1, m, n);
        if (c + 1 < n && grid[r][c + 1] != -1) ans += dfs(grid, r, c + 1, rem - 1, m, n);
        grid[r][c] = saved;
        return ans;
    }
}
