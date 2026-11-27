class Solution {
    public int kthLargest(int[][] matrix, int k) {
        int m = matrix.length, n = matrix[0].length;
        int targetRank = m * n - k + 1;
        long lo = matrix[0][0], hi = matrix[m - 1][n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            int r = m - 1, c = 0, cnt = 0;
            while (r >= 0 && c < n) {
                if (matrix[r][c] <= mid) {
                    cnt += r + 1;
                    c++;
                } else {
                    r--;
                }
            }
            if (cnt >= targetRank) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;
    }
}
