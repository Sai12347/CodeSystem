class Solution {
    public long maximumBooks(int[] books) {
        int n = books.length;
        long[] dp = new long[n];
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int i = 0; i < n; i++) {
            long b = books[i];
            long key = b - i;
            while (top > 0 && (long) books[st[top - 1]] - st[top - 1] >= key) {
                top--;
            }
            if (top > 0) {
                int j = st[top - 1];
                long cnt = i - j;
                dp[i] = dp[j] + cnt * (2L * b - cnt + 1L) / 2L;
            } else {
                long cnt = Math.min((long) (i + 1), b);
                dp[i] = cnt * (2L * b - cnt + 1L) / 2L;
            }
            if (dp[i] > ans) {
                ans = dp[i];
            }
            st[top++] = i;
        }
        return ans;
    }
}
