class Solution {
    public long minAdjacentSwapsBinary(int[] nums) {
        long ones = 0, zeros = 0;
        long swaps0First = 0, swaps1First = 0;
        for (int x : nums) {
            if (x == 0) {
                swaps0First += ones;
                zeros++;
            } else {
                swaps1First += zeros;
                ones++;
            }
        }
        return Math.min(swaps0First, swaps1First);
    }
}
