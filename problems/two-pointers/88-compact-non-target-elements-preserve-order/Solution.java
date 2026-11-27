class Solution {
    public int[] removeRangeValues(int[] nums, int low, int high) {
        int write = 0;
        for (int x : nums) {
            if (x < low || x > high) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);
    }
}
