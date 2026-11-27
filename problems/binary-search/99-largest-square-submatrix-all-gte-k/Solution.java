class Solution {
    public int largestSquareAtLeastK(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int r = 0; r < m; r++) {
            int run = 0;
            for (int c = 0; c < n; c++) {
                if (grid[r][c] < k) {
                    run++;
                }
                pref[r + 1][c + 1] = pref[r][c + 1] + run;
            }
        }
        int lo = 0, hi = Math.min(m, n);
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            boolean ok = false;
            for (int r = mid; r <= m && !ok; r++) {
                for (int c = mid; c <= n; c++) {
                    int bad = pref[r][c] - pref[r - mid][c] - pref[r][c - mid] + pref[r - mid][c - mid];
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
        return lo;
    }
}
