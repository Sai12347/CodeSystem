class Solution {
    public long countSubarrays(int[] nums, long k) {
        int left = 0;
        long windowSum = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            windowSum += nums[right];
            while (left <= right && windowSum * (right - left + 1) >= k) {
                windowSum -= nums[left];
                left++;
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
