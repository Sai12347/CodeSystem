class Solution {
    public int firstRowWithTarget(int[][] mat, int target) {
        int n = mat[0].length;
        for (int r = 0; r < mat.length; r++) {
            int[] row = mat[r];
            if (row[0] <= target && target <= row[n - 1]) {
                int lo = 0, hi = n - 1;
                while (lo <= hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] == target) {
                        return r;
                    } else if (row[mid] < target) {
                        lo = mid + 1;
                    } else {
                        hi = mid - 1;
                    }
                }
            }
        }
        return -1;
    }
}
