class Solution {
    public long maxBoundedGapSubsequence(int[] nums, int minGap, int maxGap) {
        int n = nums.length;
        long[] dp = new long[n];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int add = i - minGap;
            if (add >= 0) {
                while (head < tail && dp[dq[tail - 1]] <= dp[add]) {
                    tail--;
                }
                dq[tail++] = add;
            }
            while (head < tail && dq[head] < i - maxGap) {
                head++;
            }
            long prevBest = (head < tail && dp[dq[head]] > 0) ? dp[dq[head]] : 0L;
            dp[i] = nums[i] + prevBest;
            if (dp[i] > best) {
                best = dp[i];
            }
        }
        return best;
    }
}
