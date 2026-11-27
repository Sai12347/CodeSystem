class Solution {
    public int findFloorMatrix(int[][] mat, int target) {
        int m = mat.length, n = mat[0].length;
        int lo = 0, hi = m * n - 1;
        int ans = -1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int val = mat[mid / n][mid % n];
            if (val <= target) {
                ans = val;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return ans;
    }
}
