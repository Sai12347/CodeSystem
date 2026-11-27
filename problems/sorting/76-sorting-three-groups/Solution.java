class Solution {
    public int minimumOperations(int[] nums) {
        int dp1 = 0, dp2 = 0, dp3 = 0;
        for (int x : nums) {
            dp1 += (x == 1 ? 0 : 1);
            dp2 = Math.min(dp1, dp2 + (x == 2 ? 0 : 1));
            dp3 = Math.min(dp2, dp3 + (x == 3 ? 0 : 1));
        }
        return dp3;
    }
}
