class Solution {
    public int maxRowPlusColSum(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[] rowSum = new int[m];
        int[] colSum = new int[n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                rowSum[r] += grid[r][c];
                colSum[c] += grid[r][c];
            }
        }
        int best = Integer.MIN_VALUE;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int val = rowSum[r] + colSum[c] - grid[r][c];
                if (val > best) {
                    best = val;
                }
            }
        }
        return best;
    }
}
