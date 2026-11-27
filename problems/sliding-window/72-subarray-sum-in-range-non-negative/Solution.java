class Solution {
    public long countSubarraysSumInRange(int[] nums, int low, int high) {
        return atMost(nums, high) - atMost(nums, (long) low - 1);
    }
    private long atMost(int[] nums, long limit) {
        if (limit < 0) {
            return 0L;
        }
        int left = 0;
        long windowSum = 0;
        long total = 0;
        for (int right = 0; right < nums.length; right++) {
            windowSum += nums[right];
            while (windowSum > limit) {
                windowSum -= nums[left++];
            }
            total += right - left + 1;
        }
        return total;
    }
}
