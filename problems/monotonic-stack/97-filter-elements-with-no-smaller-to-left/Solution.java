class Solution {
    public int[] keepNoSmallerToLeft(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int x : nums) {
            if (top == 0 || x <= st[top - 1]) {
                st[top++] = x;
            }
        }
        return Arrays.copyOf(st, top);
    }
}
