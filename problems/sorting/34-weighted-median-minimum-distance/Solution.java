class Solution {
    public long minWeightedDistance(int[] pos, int[] weights) {
        int n = pos.length;
        int[] idx = new int[n];
        long totalW = 0L;
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            totalW += weights[i];
        }
        long target = (totalW + 1) / 2;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        int median = pos[0];
        while (lo <= hi) {
            int pivot = pos[idx[lo + rng.nextInt(hi - lo + 1)]];
            int lt = lo, i = lo, gt = hi;
            long leftW = 0L, eqW = 0L;
            while (i <= gt) {
                int v = pos[idx[i]];
                if (v < pivot) {
                    leftW += weights[idx[i]];
                    int t = idx[lt]; idx[lt] = idx[i]; idx[i] = t;
                    lt++; i++;
                } else if (v > pivot) {
                    int t = idx[i]; idx[i] = idx[gt]; idx[gt] = t;
                    gt--;
                } else {
                    eqW += weights[idx[i]];
                    i++;
                }
            }
            if (target <= leftW) {
                hi = lt - 1;
            } else if (target <= leftW + eqW) {
                median = pivot;
                break;
            } else {
                target -= (leftW + eqW);
                lo = gt + 1;
            }
        }
        long ans = 0L;
        for (int i = 0; i < n; i++) {
            ans += (long) weights[i] * Math.abs((long) pos[i] - median);
        }
        return ans;
    }
}
