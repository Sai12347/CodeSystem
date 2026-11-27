class Solution {
    public int countAllOnesSubmatrices(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int target = k * k;
        int ans = 0;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                if (pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] == target) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
