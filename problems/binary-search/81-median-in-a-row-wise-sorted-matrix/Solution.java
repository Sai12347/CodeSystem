class Solution {
    public int matrixMedian(int[][] mat) {
        int m = mat.length, n = mat[0].length;
        long lo = mat[0][0], hi = mat[0][n - 1];
        for (int i = 1; i < m; i++) {
            if (mat[i][0] < lo) lo = mat[i][0];
            if (mat[i][n - 1] > hi) hi = mat[i][n - 1];
        }
        int need = (m * n + 1) / 2;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            int cnt = 0;
            for (int[] row : mat) {
                int l = 0, r = n;
                while (l < r) {
                    int c = (l + r) >>> 1;
                    if (row[c] <= mid) {
                        l = c + 1;
                    } else {
                        r = c;
                    }
                }
                cnt += l;
            }
            if (cnt >= need) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;
    }
}
