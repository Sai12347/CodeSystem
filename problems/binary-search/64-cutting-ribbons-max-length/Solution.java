class Solution {
    public int maxLength(int[] ribbons, int k) {
        int lo = 0, hi = 0;
        for (int r : ribbons) {
            if (r > hi) hi = r;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long pieces = 0L;
            for (int r : ribbons) {
                pieces += r / mid;
                if (pieces >= k) {
                    break;
                }
            }
            if (pieces >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
