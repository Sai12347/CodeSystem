class Solution {
    public long maxAfterRangeAdditions(int n, int[][] updates) {
        long[] diff = new long[n + 1];
        for (int[] u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        long cur = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            if (cur > best) {
                best = cur;
            }
        }
        return best;
    }
}
