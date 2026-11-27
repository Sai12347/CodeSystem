class Solution {
    public long minSubarraySumBoundedLength(int[] nums, int minLen, int maxLen) {
        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        int[] dq = new int[n + 1];
        int head = 0, tail = 0;
        long best = Long.MAX_VALUE;
        for (int end = minLen; end <= n; end++) {
            int add = end - minLen;
            while (head < tail && pref[dq[tail - 1]] <= pref[add]) {
                tail--;
            }
            dq[tail++] = add;
            while (dq[head] < end - maxLen) {
                head++;
            }
            long val = pref[end] - pref[dq[head]];
            if (val < best) {
                best = val;
            }
        }
        return best;
    }
}
