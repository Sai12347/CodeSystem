class Solution {
    public boolean canSortWithOneSwap(int[] nums) {
        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int diff = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != s[i]) {
                diff++;
                if (diff > 2) return false;
            }
        }
        return true;
    }
}
