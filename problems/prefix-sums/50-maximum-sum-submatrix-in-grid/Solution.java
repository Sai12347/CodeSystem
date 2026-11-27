class Solution {
    public int maxSumRectangle(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int best = grid[0][0];
        for (int r1 = 0; r1 < m; r1++) {
            int[] col = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                int cur = 0;
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                    int v = col[c];
                    cur = (c == 0 || cur < 0) ? v : cur + v;
                    if (cur > best) {
                        best = cur;
                    }
                }
            }
        }
        return best;
    }
}
