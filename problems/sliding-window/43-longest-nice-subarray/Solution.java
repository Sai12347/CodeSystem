class Solution {
    public int longestNiceSubarray(int[] nums) {
        int usedBits = 0, l = 0, best = 1;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            while ((usedBits & val) != 0) {
                usedBits ^= nums[l];
                l++;
            }
            usedBits |= val;
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;
    }
}
