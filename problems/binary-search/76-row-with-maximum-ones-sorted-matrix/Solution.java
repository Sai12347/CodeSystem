class Solution {
    public int rowWithMaxOnes(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        int bestRow = 0;
        int r = 0, c = n - 1;
        while (r < m && c >= 0) {
            if (mat[r][c] == 1) {
                bestRow = r;
                c--;
            } else {
                r++;
            }
        }
        return bestRow;
    }
}
