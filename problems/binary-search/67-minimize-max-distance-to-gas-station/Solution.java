class Solution {
    public double minmaxGasDist(int[] stations, int k) {
        int n = stations.length;
        double lo = 0.0, hi = 0.0;
        for (int i = 0; i + 1 < n; i++) {
            double g = stations[i + 1] - stations[i];
            if (g > hi) hi = g;
        }
        for (int iter = 0; iter < 100; iter++) {
            double mid = (lo + hi) * 0.5;
            long need = 0L;
            for (int i = 0; i + 1 < n; i++) {
                double q = (stations[i + 1] - stations[i]) / mid;
                if (q >= (double) k + 1.0) {
                    need = (long) k + 1L;
                    break;
                }
                need += (long) Math.floor(q);
                if (need > k) {
                    break;
                }
            }
            if (need <= k) {
                hi = mid;
            } else {
                lo = mid;
            }
        }
        return hi;
    }
}
