class Solution {
    public int maxAbsoluteSum(int[] nums) {
        int pref = 0;
        int minP = 0;
        int maxP = 0;
        for (int x : nums) {
            pref += x;
            if (pref < minP) minP = pref;
            if (pref > maxP) maxP = pref;
        }
        return maxP - minP;
    }
}
