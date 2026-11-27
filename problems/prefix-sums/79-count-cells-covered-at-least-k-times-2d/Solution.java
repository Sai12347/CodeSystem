class Solution {
    public int countCoveredCells(int m, int n, int[][] rects, int k) {
        int[][] diff = new int[m + 2][n + 2];
        for (int[] rect : rects) {
            int r1 = rect[0] + 1, c1 = rect[1] + 1, r2 = rect[2] + 1, c2 = rect[3] + 1;
            diff[r1][c1]++;
            diff[r1][c2 + 1]--;
            diff[r2 + 1][c1]--;
            diff[r2 + 1][c2 + 1]++;
        }
        int ans = 0;
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                diff[r][c] += diff[r - 1][c] + diff[r][c - 1] - diff[r - 1][c - 1];
                if (diff[r][c] >= k) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
