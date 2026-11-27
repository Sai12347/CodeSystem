class Solution {
    public int longestSubarrayAtMostKEvens(int[] nums, int k) {
        int left = 0;
        int evens = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            if ((nums[right] & 1) == 0) {
                evens++;
            }
            while (evens > k) {
                if ((nums[left++] & 1) == 0) {
                    evens--;
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
