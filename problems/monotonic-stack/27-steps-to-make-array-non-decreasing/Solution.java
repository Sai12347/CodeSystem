class Solution {
    public int totalSteps(int[] nums) {
        int n = nums.length;
        int[] valSt = new int[n];
        int[] stepSt = new int[n];
        int top = 0;
        int ans = 0;
        for (int x : nums) {
            int cur = 0;
            while (top > 0 && valSt[top - 1] <= x) {
                cur = Math.max(cur, stepSt[--top]);
            }
            cur = top > 0 ? cur + 1 : 0;
            if (cur > ans) ans = cur;
            valSt[top] = x;
            stepSt[top] = cur;
            top++;
        }
        return ans;
    }
}
