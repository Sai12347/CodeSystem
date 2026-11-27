class Solution {
    public int[] searchRangeMatrix(int[][] matrix, int target) {
        int m = matrix.length, n = matrix[0].length;
        int total = m * n;

        int lo = 0, hi = total;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (matrix[mid / n][mid % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int first = lo;
        if (first == total || matrix[first / n][first % n] != target) {
            return new int[]{-1, -1, -1, -1};
        }

        lo = first;
        hi = total;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (matrix[mid / n][mid % n] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int last = lo - 1;
        return new int[]{first / n, first % n, last / n, last % n};
    }
}
