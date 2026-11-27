class Solution {
    public long[] findPrefixScore(int[] nums) {
        int n = nums.length;
        long[] ans = new long[n];
        long mx = 0;
        long running = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] > mx) {
                mx = nums[i];
            }
            running += nums[i] + mx;
            ans[i] = running;
        }
        return ans;
    }
}
