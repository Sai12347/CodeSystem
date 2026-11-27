class Solution {
    public long sumNextGreaterDistances(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int j = 0; j < n; j++) {
            int x = nums[j];
            while (top > 0 && nums[st[top - 1]] < x) {
                ans += j - st[--top];
            }
            st[top++] = j;
        }
        return ans;
    }
}
