class Solution {
    public int minSpeedOnTime(int[] dist, double hour) {
        int n = dist.length;
        long hour100 = Math.round(hour * 100.0);
        if (hour100 <= (long) (n - 1) * 100L) {
            return -1;
        }
        int lo = 1, hi = 10_000_000;
        if (!can(dist, hour100, hi)) {
            return -1;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (can(dist, hour100, mid)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
    private boolean can(int[] dist, long hour100, int speed) {
        int n = dist.length;
        long fullHours = 0L;
        for (int i = 0; i < n - 1; i++) {
            fullHours += (dist[i] + speed - 1) / speed;
        }
        long rem100 = hour100 - fullHours * 100L;
        if (rem100 <= 0L) {
            return false;
        }
        if (rem100 >= 10_000_000L) {
            return true;
        }
        return (long) dist[n - 1] * 100L <= rem100 * speed;
    }
}
