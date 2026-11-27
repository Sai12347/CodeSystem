class Solution {
    public int maxMinSubmatrix(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        long lo = grid[0][0], hi = grid[0][0];
        for (int[] row : grid) {
            for (int v : row) {
                if (v < lo) lo = v;
                if (v > hi) hi = v;
            }
        }
        int[][] pref = new int[m + 1][n + 1];
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            for (int r = 0; r < m; r++) {
                int run = 0;
                for (int c = 0; c < n; c++) {
                    if (grid[r][c] < mid) {
                        run++;
                    }
                    pref[r + 1][c + 1] = pref[r][c + 1] + run;
                }
            }
            boolean ok = false;
            for (int r = k; r <= m && !ok; r++) {
                for (int c = k; c <= n; c++) {
                    int bad = pref[r][c] - pref[r - k][c] - pref[r][c - k] + pref[r - k][c - k];
                    if (bad == 0) {
                        ok = true;
                        break;
                    }
                }
            }
            if (ok) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return (int) lo;
    }
}
