class Solution {
    public int[] removeWithGreaterToRight(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
            }
            st[top++] = x;
        }
        return Arrays.copyOf(st, top);
    }
}
