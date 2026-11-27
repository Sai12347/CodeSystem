class Solution {
    public int countStrictlyGreater(int[][] matrix, int target) {
        int m = matrix.length, n = matrix[0].length;
        int r = 0, c = n - 1;
        int cnt = 0;
        while (r < m && c >= 0) {
            if (matrix[r][c] > target) {
                cnt += m - r;
                c--;
            } else {
                r++;
            }
        }
        return cnt;
    }
}
