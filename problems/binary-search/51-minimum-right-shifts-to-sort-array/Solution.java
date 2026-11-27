class Solution {
    public int minimumRightShifts(int[] nums) {
        int n = nums.length;
        int dropIdx = -1;
        for (int i = 0; i < n - 1; i++) {
            if (nums[i] > nums[i + 1]) {
                if (dropIdx != -1) {
                    return -1;
                }
                dropIdx = i;
            }
        }
        if (dropIdx == -1) {
            return 0;
        }
        return nums[n - 1] < nums[0] ? (n - 1 - dropIdx) : -1;
    }
}
