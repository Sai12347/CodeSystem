class Solution {
    public int maxOperations(int[] nums, int k) {
        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int ops = 0;
        while (left < right) {
            long s = (long) nums[left] + nums[right];
            if (s == k) {
                ops++;
                left++;
                right--;
            } else if (s < k) {
                left++;
            } else {
                right--;
            }
        }
        return ops;
    }
}
