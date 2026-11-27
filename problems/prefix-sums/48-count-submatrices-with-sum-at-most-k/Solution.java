class Solution {
    public int countSubmatricesAtMostK(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            long[] col = new long[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                int left = 0;
                long cur = 0;
                for (int right = 0; right < n; right++) {
                    cur += col[right];
                    while (cur > k) {
                        cur -= col[left++];
                    }
                    total += right - left + 1;
                }
            }
        }
        return total;
    }
}
