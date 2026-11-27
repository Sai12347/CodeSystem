class Solution {
    public int[] leftRightDifference(int[] nums) {
        long right = 0;
        for (int x : nums) {
            right += x;
        }
        long left = 0;
        int[] ans = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            right -= nums[i];
            ans[i] = (int) Math.abs(left - right);
            left += nums[i];
        }
        return ans;
    }
}
