class Solution {
    public boolean isZeroArray(int[] nums, int[][] queries) {
        int n = nums.length;
        int[] diff = new int[n + 1];
        for (int[] q : queries) {
            diff[q[0]]++;
            diff[q[1] + 1]--;
        }
        int cov = 0;
        for (int i = 0; i < n; i++) {
            cov += diff[i];
            if (cov < nums[i]) {
                return false;
            }
        }
        return true;
    }
}
