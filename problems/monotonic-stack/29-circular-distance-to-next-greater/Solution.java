class Solution {
    public int[] circularDistanceToNextGreater(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < 2 * n; i++) {
            int cur = nums[i % n];
            while (top > 0 && nums[st[top - 1]] < cur) {
                int idx = st[--top];
                res[idx] = i - idx;
            }
            if (i < n) {
                st[top++] = i;
            }
        }
        return res;
    }
}
