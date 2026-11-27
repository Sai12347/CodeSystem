class Solution {
    public int findMaxK(int[] nums) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        while (left < right && nums[left] < 0 && nums[right] > 0) {
            int s = nums[left] + nums[right];
            if (s == 0) {
                return nums[right];
            } else if (s < 0) {
                left++;
            } else {
                right--;
            }
        }
        return -1;
    }
}
