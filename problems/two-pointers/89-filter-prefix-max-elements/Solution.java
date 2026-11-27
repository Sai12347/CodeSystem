class Solution {
    public int[] filterPrefixMaxima(int[] nums) {
        int write = 0;
        for (int x : nums) {
            if (write == 0 || x >= nums[write - 1]) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);
    }
}
