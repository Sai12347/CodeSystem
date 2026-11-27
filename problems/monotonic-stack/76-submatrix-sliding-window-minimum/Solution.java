class Solution {
    public int[][] minSubmatrixWindow(int[][] grid, int k) {
        int m = grid.length;
        int n = grid[0].length;
        int cols = n - k + 1;
        int rows = m - k + 1;
        int[][] rowMin = new int[m][cols];
        int[] dq = new int[Math.max(m, n)];
        for (int r = 0; r < m; r++) {
            int[] row = grid[r];
            int head = 0, tail = 0;
            for (int c = 0; c < n; c++) {
                int val = row[c];
                while (head < tail && row[dq[tail - 1]] >= val) {
                    tail--;
                }
                dq[tail++] = c;
                if (dq[head] <= c - k) {
                    head++;
                }
                if (c >= k - 1) {
                    rowMin[r][c - k + 1] = row[dq[head]];
                }
            }
        }
        int[][] res = new int[rows][cols];
        for (int c = 0; c < cols; c++) {
            int head = 0, tail = 0;
            for (int r = 0; r < m; r++) {
                int val = rowMin[r][c];
                while (head < tail && rowMin[dq[tail - 1]][c] >= val) {
                    tail--;
                }
                dq[tail++] = r;
                if (dq[head] <= r - k) {
                    head++;
                }
                if (r >= k - 1) {
                    res[r - k + 1][c] = rowMin[dq[head]][c];
                }
            }
        }
        return res;
    }
}
