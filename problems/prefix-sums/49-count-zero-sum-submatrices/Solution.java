class Solution {
    public int countZeroSumSubmatrices(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            int[] col = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                Map<Integer, Integer> freq = new HashMap<>();
                freq.put(0, 1);
                int pref = 0;
                for (int v : col) {
                    pref += v;
                    int cnt = freq.getOrDefault(pref, 0);
                    total += cnt;
                    freq.put(pref, cnt + 1);
                }
            }
        }
        return total;
    }
}
