class Solution {
    public int maxSumTwoNoOverlap(int[] nums, int firstLen, int secondLen) {
        return Math.max(best(nums, firstLen, secondLen), best(nums, secondLen, firstLen));
    }

    private int best(int[] nums, int L, int M) {
        int sumL = 0, sumM = 0;
        for (int i = 0; i < L; i++) sumL += nums[i];
        for (int i = L; i < L + M; i++) sumM += nums[i];
        int maxL = sumL;
        int ans = maxL + sumM;
        for (int i = L + M; i < nums.length; i++) {
            sumL += nums[i - M] - nums[i - M - L];
            sumM += nums[i] - nums[i - M];
            if (sumL > maxL) maxL = sumL;
            if (maxL + sumM > ans) ans = maxL + sumM;
        }
        return ans;
    }
}
