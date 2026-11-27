class Solution {
    public long countSubarraysAtMostKOdds(int[] nums, int k) {
        int left = 0;
        int odds = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            odds += (nums[right] & 1);
            while (odds > k) {
                odds -= (nums[left++] & 1);
            }
            ans += right - left + 1;
        }
        return ans;
    }
}
