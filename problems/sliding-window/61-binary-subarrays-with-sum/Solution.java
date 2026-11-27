class Solution {
    public int numSubarraysWithSum(int[] nums, int goal) {
        return atMost(nums, goal) - atMost(nums, goal - 1);
    }
    private int atMost(int[] nums, int target) {
        if (target < 0) {
            return 0;
        }
        int left = 0;
        int cur = 0;
        int total = 0;
        for (int right = 0; right < nums.length; right++) {
            cur += nums[right];
            while (cur > target) {
                cur -= nums[left++];
            }
            total += right - left + 1;
        }
        return total;
    }
}
