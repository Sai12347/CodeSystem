class Solution {
    public int minimumDifference(int[] nums, int k) {
        if (k <= 1) return 0;
        Arrays.sort(nums);
        int best = nums[k - 1] - nums[0];
        for (int i = 1; i <= nums.length - k; i++) {
            int diff = nums[i + k - 1] - nums[i];
            if (diff < best) best = diff;
        }
        return best;
    }
}
