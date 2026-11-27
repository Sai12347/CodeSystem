class Solution {
    public int maxScore(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int INF = 1_000_000_000;
        int[] colMin = new int[n];
        Arrays.fill(colMin, INF);
        int ans = -INF;
        for (int i = 0; i < m; i++) {
            int rowPref = INF;
            for (int j = 0; j < n; j++) {
                int prevMin = Math.min(rowPref, colMin[j]);
                int val = grid[i][j];
                if (prevMin < INF) {
                    ans = Math.max(ans, val - prevMin);
                }
                int curMin = Math.min(val, prevMin);
                colMin[j] = curMin;
                rowPref = curMin;
            }
        }
        return ans;
    }
}
