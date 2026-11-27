class Solution {
    public int largestValidSubarray(int[] nums, int threshold) {
        int n = nums.length;
        int[] st = new int[n + 1];
        int top = 0;
        int best = -1;
        for (int i = 0; i <= n; i++) {
            int cur = i < n ? nums[i] : 0;
            while (top > 0 && nums[st[top - 1]] >= cur) {
                int h = nums[st[--top]];
                int w = top == 0 ? i : i - st[top - 1] - 1;
                if ((long) h * w > threshold && w > best) {
                    best = w;
                }
            }
            st[top++] = i;
        }
        return best;
    }
}
