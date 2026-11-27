class Solution {
    public int longestSubarrayWithProductAtMostK(int[] nums, long k) {
        if (k == 0) {
            return 0;
        }
        long prod = 1;
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            if (val > k) {
                prod = 1;
                left = right + 1;
                continue;
            }
            while (prod > k / val) {
                prod /= nums[left++];
            }
            prod *= val;
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
