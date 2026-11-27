class Solution {
    public int[] distanceToPreviousGreater(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && nums[st[top - 1]] <= x) {
                top--;
            }
            if (top > 0) {
                res[i] = i - st[top - 1];
            }
            st[top++] = i;
        }
        return res;
    }
}
