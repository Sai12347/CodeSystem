class Solution {
    public long repairCars(int[] ranks, int cars) {
        int minRank = ranks[0];
        for (int r : ranks) {
            if (r < minRank) {
                minRank = r;
            }
        }
        long lo = 1L;
        long hi = (long) minRank * cars * cars;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long done = 0;
            for (int r : ranks) {
                long q = mid / r;
                long c = (long) Math.sqrt((double) q);
                while ((c + 1) * (c + 1) <= q) {
                    c++;
                }
                while (c * c > q) {
                    c--;
                }
                done += c;
                if (done >= cars) {
                    break;
                }
            }
            if (done >= cars) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
