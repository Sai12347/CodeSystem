class Solution {
    public long maxRunTime(int n, int[] batteries) {
        long sum = 0L;
        for (int b : batteries) {
            sum += b;
        }
        long lo = 1L, hi = sum / n;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            long power = 0L;
            long need = (long) n * mid;
            for (int b : batteries) {
                power += Math.min((long) b, mid);
                if (power >= need) {
                    break;
                }
            }
            if (power >= need) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;
    }
}
