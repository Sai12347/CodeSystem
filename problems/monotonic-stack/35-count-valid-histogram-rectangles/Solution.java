class Solution {
    public long countHistogramRectangles(int[] heights) {
        int n = heights.length;
        long[] dp = new long[n];
        int[] st = new int[n];
        int top = 0;
        long ans = 0L;
        for (int i = 0; i < n; i++) {
            long h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int p = top > 0 ? st[top - 1] : -1;
            long prevDp = p >= 0 ? dp[p] : 0L;
            dp[i] = prevDp + (long) (i - p) * (h * (h + 1) / 2);
            ans += dp[i];
            st[top++] = i;
        }
        return ans;
    }
}
