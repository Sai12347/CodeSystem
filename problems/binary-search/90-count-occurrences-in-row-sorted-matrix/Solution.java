class Solution {
    public int countOccurrencesMatrix(int[][] mat, int target) {
        int n = mat[0].length;
        int total = 0;
        for (int[] row : mat) {
            if (row[0] <= target && target <= row[n - 1]) {
                int lo = 0, hi = n;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] < target) {
                        lo = mid + 1;
                    } else {
                        hi = mid;
                    }
                }
                int left = lo;
                lo = left;
                hi = n;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] <= target) {
                        lo = mid + 1;
                    } else {
                        hi = mid;
                    }
                }
                total += lo - left;
            }
        }
        return total;
    }
}
