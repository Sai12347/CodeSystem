class Solution {
    public int countPivotCandidates(int[] nums) {
        int n = nums.length;
        int[] suffixMin = new int[n];
        suffixMin[n - 1] = nums[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            suffixMin[i] = Math.min(nums[i], suffixMin[i + 1]);
        }
        int count = 0;
        int prefixMax = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            boolean leftOk = (i == 0) || (prefixMax < nums[i]);
            boolean rightOk = (i == n - 1) || (nums[i] < suffixMin[i + 1]);
            if (leftOk && rightOk) {
                count++;
            }
            if (nums[i] > prefixMax) {
                prefixMax = nums[i];
            }
        }
        return count;
    }
}
