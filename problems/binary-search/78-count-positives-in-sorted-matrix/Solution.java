class Solution {
    public int countPositives(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int r = 0, c = n - 1;
        int cnt = 0;
        while (r < m && c >= 0) {
            if (grid[r][c] > 0) {
                cnt += m - r;
                c--;
            } else {
                r++;
            }
        }
        return cnt;
    }
}
