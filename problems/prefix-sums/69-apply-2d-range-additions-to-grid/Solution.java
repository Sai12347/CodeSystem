class Solution {
    public int[][] apply2DRangeAdditions(int m, int n, int[][] updates) {
        int[][] diff = new int[m + 1][n + 1];
        for (int[] u : updates) {
            int r1 = u[0], c1 = u[1], r2 = u[2], c2 = u[3], d = u[4];
            diff[r1][c1] += d;
            diff[r1][c2 + 1] -= d;
            diff[r2 + 1][c1] -= d;
            diff[r2 + 1][c2 + 1] += d;
        }
        int[][] res = new int[m][n];
        for (int i = 0; i < m; i++) {
            int rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += diff[i][j];
                int above = (i > 0) ? res[i - 1][j] : 0;
                res[i][j] = above + rowSum;
            }
        }
        return res;
    }
}
