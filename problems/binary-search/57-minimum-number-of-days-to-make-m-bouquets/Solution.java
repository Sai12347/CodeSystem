class Solution {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) {
            return -1;
        }
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) {
            if (d < lo) lo = d;
            if (d > hi) hi = d;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int bouquets = 0, consec = 0;
            for (int d : bloomDay) {
                if (d <= mid) {
                    consec++;
                    if (consec == k) {
                        bouquets++;
                        consec = 0;
                    }
                } else {
                    consec = 0;
                }
            }
            if (bouquets >= m) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
