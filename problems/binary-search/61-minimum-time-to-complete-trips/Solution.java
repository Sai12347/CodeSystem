class Solution {
    public long minimumTime(int[] time, int totalTrips) {
        long minT = Long.MAX_VALUE;
        for (int t : time) {
            if (t < minT) minT = t;
        }
        long lo = 1L, hi = minT * totalTrips;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long trips = 0L;
            for (int t : time) {
                trips += mid / t;
                if (trips >= totalTrips) {
                    break;
                }
            }
            if (trips >= totalTrips) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
