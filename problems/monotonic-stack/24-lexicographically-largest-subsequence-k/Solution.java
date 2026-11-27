class Solution {
    public int[] largestSubsequence(int[] nums, int k) {
        int n = nums.length;
        int rem = n - k;
        int[] st = new int[n];
        int top = 0;
        for (int x : nums) {
            while (top > 0 && rem > 0 && st[top - 1] < x) {
                top--;
                rem--;
            }
            st[top++] = x;
        }
        return Arrays.copyOf(st, k);
    }
}
