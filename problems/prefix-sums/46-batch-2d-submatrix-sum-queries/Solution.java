class Solution {
    public long[] submatrixSumQueries(int[][] grid, int[][] queries) {
        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long[] res = new long[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int r1 = queries[i][0], c1 = queries[i][1];
            int r2 = queries[i][2], c2 = queries[i][3];
            res[i] = pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
        }
        return res;
    }
}
