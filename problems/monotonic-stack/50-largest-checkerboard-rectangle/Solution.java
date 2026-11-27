class Solution {
    public int largestCheckerboardRectangle(int[][] matrix) {
        int m = matrix.length;
        int n = matrix[0].length;
        int[] h0 = new int[n];
        int[] h1 = new int[n];
        int[] st = new int[n + 1];
        int best = 1;
        for (int r = 0; r < m; r++) {
            int[] row = matrix[r];
            for (int c = 0; c < n; c++) {
                if ((row[c] ^ ((r + c) & 1)) == 0) {
                    h0[c]++;
                    h1[c] = 0;
                } else {
                    h1[c]++;
                    h0[c] = 0;
                }
            }
            best = Math.max(best, maxHist(h0, st));
            best = Math.max(best, maxHist(h1, st));
        }
        return best;
    }
    private int maxHist(int[] heights, int[] st) {
        int n = heights.length;
        int top = 0;
        int res = 0;
        for (int i = 0; i <= n; i++) {
            int cur = (i < n) ? heights[i] : 0;
            while (top > 0 && heights[st[top - 1]] > cur) {
                int h = heights[st[--top]];
                int left = (top > 0) ? st[top - 1] : -1;
                int area = h * (i - left - 1);
                if (area > res) {
                    res = area;
                }
            }
            st[top++] = i;
        }
        return res;
    }
}
