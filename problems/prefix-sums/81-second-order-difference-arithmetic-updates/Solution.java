class Solution {
    public long[] applyArithmeticUpdates(int n, int[][] updates) {
        long[] d2 = new long[n + 2];
        for (int[] u : updates) {
            int l = u[0], r = u[1];
            long first = u[2], step = u[3];
            long last = first + (long) (r - l) * step;
            d2[l] += first;
            d2[l + 1] += step - first;
            d2[r + 1] -= last + step;
            d2[r + 2] += last;
        }
        long[] ans = new long[n];
        long cur1 = 0;
        long cur2 = 0;
        for (int i = 0; i < n; i++) {
            cur1 += d2[i];
            cur2 += cur1;
            ans[i] = cur2;
        }
        return ans;
    }
}
