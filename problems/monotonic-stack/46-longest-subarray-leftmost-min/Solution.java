class Solution {
    public int longestLeftmostMin(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 1;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && nums[st[top - 1]] > x) {
                int idx = st[--top];
                int len = i - idx;
                if (len > best) {
                    best = len;
                }
            }
            st[top++] = i;
        }
        while (top > 0) {
            int idx = st[--top];
            int len = n - idx;
            if (len > best) {
                best = len;
            }
        }
        return best;
    }
}
