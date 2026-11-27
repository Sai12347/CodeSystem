class Solution {
    public int maxStrictlyLargerDistance(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            if (top == 0 || nums[i] < nums[st[top - 1]]) {
                st[top++] = i;
            }
        }
        int ans = 0;
        for (int j = n - 1; j >= 0; j--) {
            int x = nums[j];
            while (top > 0 && nums[st[top - 1]] < x) {
                int i = st[--top];
                if (j - i > ans) {
                    ans = j - i;
                }
            }
        }
        return ans;
    }
}
