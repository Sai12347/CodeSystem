class Solution {
    public int countBalancedSplits(int[] nums) {
        long total = 0;
        for (int x : nums) {
            total += x;
        }
        if ((total & 1L) != 0) {
            return 0;
        }
        long target = total / 2;
        long left = 0;
        int ans = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            left += nums[i];
            if (left == target) {
                ans++;
            }
        }
        return ans;
    }
}
