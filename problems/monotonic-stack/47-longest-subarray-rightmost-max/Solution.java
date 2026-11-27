class Solution {
    public int longestRightmostMax(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 1;
        for (int r = 0; r < n; r++) {
            int x = nums[r];
            while (top > 0 && nums[st[top - 1]] <= x) {
                top--;
            }
            int left = (top > 0) ? st[top - 1] : -1;
            int len = r - left;
            if (len > best) {
                best = len;
            }
            st[top++] = r;
        }
        return best;
    }
}
