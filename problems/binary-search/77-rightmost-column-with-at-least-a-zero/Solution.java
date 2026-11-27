class Solution {
    public int rightmostColumnWithZero(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int ans = -1;
        int r = 0, c = 0;
        while (r < m && c < n) {
            if (mat[r][c] == 0) {
                ans = c;
                c++;
            } else {
                r++;
            }
        }
        return ans;
    }
}
