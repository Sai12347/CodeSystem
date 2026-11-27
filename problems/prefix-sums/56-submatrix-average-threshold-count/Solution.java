class Solution {
    public int countSubmatricesWithAverage(int[][] grid, int k, int threshold) {
        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long target = (long) k * k * threshold;
        int ans = 0;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (s >= target) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
