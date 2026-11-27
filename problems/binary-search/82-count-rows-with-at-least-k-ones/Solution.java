class Solution {
    public int countRowsWithAtLeastKOnes(int[][] mat, int k) {
        int n = mat[0].length;
        int ans = 0;
        for (int[] row : mat) {
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (row[mid] == 0) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            if (n - lo >= k) {
                ans++;
            }
        }
        return ans;
    }
}
