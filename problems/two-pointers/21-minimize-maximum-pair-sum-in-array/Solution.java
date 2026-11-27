class Solution {
    public int minPairSum(int[] nums) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int best = 0;
        while (left < right) {
            int s = nums[left] + nums[right];
            if (s > best) best = s;
            left++;
            right--;
        }
        return best;
    }
}
