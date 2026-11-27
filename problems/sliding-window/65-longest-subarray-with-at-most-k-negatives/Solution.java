class Solution {
    public int longestSubarrayAtMostKNegatives(int[] nums, int k) {
        int left = 0;
        int negs = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] < 0) {
                negs++;
            }
            while (negs > k) {
                if (nums[left++] < 0) {
                    negs--;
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
