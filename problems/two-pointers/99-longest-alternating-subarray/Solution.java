class Solution {
    public int alternatingSubarray(int[] nums) {
        int n = nums.length;
        int best = -1;
        int i = 0;
        while (i < n - 1) {
            if (nums[i + 1] - nums[i] != 1) {
                i++;
                continue;
            }
            int j = i + 2;
            while (j < n && nums[j] == nums[j - 2]) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j - 1;
        }
        return best;
    }
}
