class Solution {
    public int[] distanceToNextSmaller(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && nums[st[top - 1]] > x) {
                int idx = st[--top];
                res[idx] = i - idx;
            }
            st[top++] = i;
        }
        return res;
    }
}
