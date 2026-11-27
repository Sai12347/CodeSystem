class Solution {
    public int twoSumLessThanK(int[] nums, int k) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int best = -1;
        while (left < right) {
            int s = nums[left] + nums[right];
            if (s < k) {
                if (s > best) best = s;
                left++;
            } else {
                right--;
            }
        }
        return best;
    }
}
