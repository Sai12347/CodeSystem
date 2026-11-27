class Solution {
    public long validSubarrays(int[] nums) {
        int[] st = new int[nums.length];
        int top = 0;
        long ans = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] > x) {
                top--;
            }
            st[top++] = x;
            ans += top;
        }
        return ans;
    }
}
