class Solution {
    public int maximumBeauty(int[] nums, int k) {
        Arrays.sort(nums);
        long limit = 2L * k;
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            while ((long) nums[right] - nums[left] > limit) {
                left++;
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
