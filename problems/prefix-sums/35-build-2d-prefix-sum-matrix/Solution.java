class Solution {
    public int[][] buildPrefixMatrix(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int[][] res = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int val = grid[i][j];
                if (i > 0) val += res[i - 1][j];
                if (j > 0) val += res[i][j - 1];
                if (i > 0 && j > 0) val -= res[i - 1][j - 1];
                res[i][j] = val;
            }
        }
        return res;
    }
}
