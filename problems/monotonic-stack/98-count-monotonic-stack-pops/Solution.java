class Solution {
    public int countMonotonicPops(int[] nums) {
        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int pops = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
                pops++;
            }
            st[top++] = x;
        }
        return pops;
    }
}
