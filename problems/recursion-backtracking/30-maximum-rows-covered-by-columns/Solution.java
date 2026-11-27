class Solution {
    public int maximumRows(int[][] matrix, int numSelect) {
        int m = matrix.length, n = matrix[0].length;
        int[] rowMasks = new int[m];
        for (int i = 0; i < m; i++) {
            int mask = 0;
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1) mask |= (1 << j);
            }
            rowMasks[i] = mask;
        }
        int[] best = new int[1];
        dfs(rowMasks, n, 0, numSelect, 0, best);
        return best[0];
    }

    private void dfs(int[] rowMasks, int n, int col, int left, int chosen, int[] best) {
        if (left == 0) {
            int cnt = 0;
            for (int rm : rowMasks) {
                if ((rm & chosen) == rm) cnt++;
            }
            if (cnt > best[0]) best[0] = cnt;
            return;
        }
        if (n - col < left) return;
        dfs(rowMasks, n, col + 1, left - 1, chosen | (1 << col), best);
        dfs(rowMasks, n, col + 1, left, chosen, best);
    }
}
