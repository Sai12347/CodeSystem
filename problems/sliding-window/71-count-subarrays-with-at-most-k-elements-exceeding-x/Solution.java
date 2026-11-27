class Solution {
    public long countSubarraysAtMostKExceeding(int[] nums, int threshold, int k) {
        int left = 0;
        int exceed = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] > threshold) {
                exceed++;
            }
            while (exceed > k) {
                if (nums[left++] > threshold) {
                    exceed--;
                }
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
