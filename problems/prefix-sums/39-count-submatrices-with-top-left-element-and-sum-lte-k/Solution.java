class Solution {
    public int countSubmatrices(int[][] grid, int k) {
        int n = grid[0].length;
        long[] colSum = new long[n];
        int ans = 0;
        for (int[] row : grid) {
            long running = 0;
            for (int j = 0; j < n; j++) {
                colSum[j] += row[j];
                running += colSum[j];
                if (running <= k) {
                    ans++;
                }
            }
        }
        return ans;
    }
}
