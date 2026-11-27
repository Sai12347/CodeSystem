class Solution {
    public int[] nextGreaterOrEqualRight(int[] nums) {
        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && nums[st[top - 1]] <= x) {
                res[st[--top]] = x;
            }
            st[top++] = i;
        }
        return res;
    }
}
