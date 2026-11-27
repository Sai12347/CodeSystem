class Solution {
    public int longestConsecutivePath(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] memo = new int[m][n];
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                ans = Math.max(ans, dfs(grid, r, c, m, n, memo));
            }
        }
        return ans;
    }

    private int dfs(int[][] grid, int r, int c, int m, int n, int[][] memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int target = grid[r][c] + 1;
        int best = 1;
        if (r > 0 && grid[r - 1][c] == target) best = Math.max(best, 1 + dfs(grid, r - 1, c, m, n, memo));
        if (r + 1 < m && grid[r + 1][c] == target) best = Math.max(best, 1 + dfs(grid, r + 1, c, m, n, memo));
        if (c > 0 && grid[r][c - 1] == target) best = Math.max(best, 1 + dfs(grid, r, c - 1, m, n, memo));
        if (c + 1 < n && grid[r][c + 1] == target) best = Math.max(best, 1 + dfs(grid, r, c + 1, m, n, memo));
        memo[r][c] = best;
        return best;
    }
}
