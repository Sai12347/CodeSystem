class Solution {
    public int[] keepAtMostK(int[] nums, int k) {
        int write = 0;
        for (int x : nums) {
            if (write < k || x != nums[write - k]) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);
    }
}
