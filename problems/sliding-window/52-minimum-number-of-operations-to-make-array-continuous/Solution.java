class Solution {
    public int minOperations(int[] nums) {
        int n = nums.length;
        Arrays.sort(nums);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || nums[i] != nums[i - 1]) {
                nums[m++] = nums[i];
            }
        }
        int bestKeep = 0;
        int right = 0;
        for (int left = 0; left < m; left++) {
            long limit = (long) nums[left] + n - 1;
            while (right < m && nums[right] <= limit) {
                right++;
            }
            int keep = right - left;
            if (keep > bestKeep) {
                bestKeep = keep;
            }
        }
        return n - bestKeep;
    }
}
