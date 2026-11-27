class Solution {
    public int largestUniformRectangle(int[][] matrix) {
        int m = matrix.length;
        int n = matrix[0].length;
        int[] heights = new int[n];
        int[] st = new int[n + 1];
        int best = 1;
        for (int r = 0; r < m; r++) {
            int[] row = matrix[r];
            for (int c = 0; c < n; c++) {
                if (r > 0 && row[c] == matrix[r - 1][c]) {
                    heights[c]++;
                } else {
                    heights[c] = 1;
                }
            }
            int c = 0;
            while (c < n) {
                int segL = c;
                int val = row[c];
                while (c < n && row[c] == val) {
                    c++;
                }
                int segR = c;
                int top = 0;
                for (int idx = segL; idx <= segR; idx++) {
                    int curH = (idx < segR) ? heights[idx] : 0;
                    while (top > 0 && heights[st[top - 1]] > curH) {
                        int h = heights[st[--top]];
                        int leftBound = (top > 0) ? st[top - 1] : segL - 1;
                        int area = h * (idx - leftBound - 1);
                        if (area > best) {
                            best = area;
                        }
                    }
                    st[top++] = idx;
                }
            }
        }
        return best;
    }
}
