class Solution {
    public long countColorTriplets(int[] nums) {
        long c0 = 0, c01 = 0, c012 = 0;
        for (int x : nums) {
            if (x == 0) {
                c0++;
            } else if (x == 1) {
                c01 += c0;
            } else {
                c012 += c01;
            }
        }
        return c012;
    }
}
