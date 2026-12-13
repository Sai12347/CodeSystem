class Solution {
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1, hi = 0;
        for (int q : quantities) {
            if (q > hi) hi = q;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long stores = 0L;
            for (int q : quantities) {
                stores += (q + mid - 1) / mid;
            }
            if (stores <= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
