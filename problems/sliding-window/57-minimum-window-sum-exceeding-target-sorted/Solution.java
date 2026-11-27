class Solution {
    public int minSubArrayLenStrictlyGreater(int[] nums, int target) {
        int n = nums.length;
        int left = 0;
        long windowSum = 0;
        int best = n + 1;
        for (int right = 0; right < n; right++) {
            windowSum += nums[right];
            while (windowSum > target) {
                int cur = right - left + 1;
                if (cur < best) {
                    best = cur;
                }
                windowSum -= nums[left++];
            }
        }
        return best <= n ? best : 0;
    }
}
