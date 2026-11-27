class Solution {
    public long maxCellAfter2DAdditions(int m, int n, int[][] updates) {
        long[][] diff = new long[m + 2][n + 2];
        for (int[] u : updates) {
            int r1 = u[0] + 1, c1 = u[1] + 1, r2 = u[2] + 1, c2 = u[3] + 1;
            long val = u[4];
            diff[r1][c1] += val;
            diff[r1][c2 + 1] -= val;
            diff[r2 + 1][c1] -= val;
            diff[r2 + 1][c2 + 1] += val;
        }
        long best = Long.MIN_VALUE;
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                diff[r][c] += diff[r - 1][c] + diff[r][c - 1] - diff[r - 1][c - 1];
                if (diff[r][c] > best) {
                    best = diff[r][c];
                }
            }
        }
        return best;
    }
}
