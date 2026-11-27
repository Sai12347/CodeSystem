class Solution {
    public int maxMonotonicStackSize(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
            }
            st[top++] = x;
            if (top > best) {
                best = top;
            }
        }
        return best;
    }
}
