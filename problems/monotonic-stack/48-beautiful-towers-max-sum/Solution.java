class Solution {
    public long maximumSumOfHeights(int[] maxHeights) {
        int n = maxHeights.length;
        long[] pref = new long[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            long h = maxHeights[i];
            while (top > 0 && maxHeights[st[top - 1]] >= h) {
                top--;
            }
            if (top > 0) {
                int prev = st[top - 1];
                pref[i] = pref[prev] + (long) (i - prev) * h;
            } else {
                pref[i] = (long) (i + 1) * h;
            }
            st[top++] = i;
        }
        long[] suff = new long[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            long h = maxHeights[i];
            while (top > 0 && maxHeights[st[top - 1]] >= h) {
                top--;
            }
            if (top > 0) {
                int nxt = st[top - 1];
                suff[i] = suff[nxt] + (long) (nxt - i) * h;
            } else {
                suff[i] = (long) (n - i) * h;
            }
            st[top++] = i;
        }
        long best = 0;
        for (int i = 0; i < n; i++) {
            long total = pref[i] + suff[i] - maxHeights[i];
            if (total > best) {
                best = total;
            }
        }
        return best;
    }
}
