class Solution {
    public long countSubarraysRightmostMax(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int r = 0; r < n; r++) {
            int x = nums[r];
            while (top > 0 && nums[st[top - 1]] <= x) {
                top--;
            }
            int left = (top > 0) ? st[top - 1] : -1;
            ans += r - left;
            st[top++] = r;
        }
        return ans;
    }
}
