class Solution {
    public int maxSubarraySum(int[] nums, int k) {
        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        int maxS = cur;
        for (int i = k; i < nums.length; i++) {
            cur += nums[i] - nums[i - k];
            if (cur > maxS) maxS = cur;
        }
        return maxS;
    }
}
