class Solution {
    public int countInRange(int[][] matrix, int low, int high) {
        int m = matrix.length, n = matrix[0].length;
        int leHigh = 0;
        int r = m - 1, c = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] <= high) {
                leHigh += r + 1;
                c++;
            } else {
                r--;
            }
        }
        int ltLow = 0;
        r = m - 1;
        c = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] < low) {
                ltLow += r + 1;
                c++;
            } else {
                r--;
            }
        }
        return leHigh - ltLow;
    }
}
