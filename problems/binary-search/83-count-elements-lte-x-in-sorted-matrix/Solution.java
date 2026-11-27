class Solution {
    public int countLessOrEqual(int[][] matrix, int target) {
        int m = matrix.length, n = matrix[0].length;
        int r = m - 1, c = 0;
        int cnt = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] <= target) {
                cnt += r + 1;
                c++;
            } else {
                r--;
            }
        }
        return cnt;
    }
}
