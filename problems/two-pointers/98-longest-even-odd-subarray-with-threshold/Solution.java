class Solution {
    public int longestAlternatingSubarray(int[] nums, int threshold) {
        int n = nums.length;
        int best = 0;
        int i = 0;
        while (i < n) {
            if (nums[i] > threshold || (nums[i] & 1) != 0) {
                i++;
                continue;
            }
            int j = i + 1;
            while (j < n && nums[j] <= threshold && (nums[j] & 1) != (nums[j - 1] & 1)) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j;
        }
        return best;
    }
}
