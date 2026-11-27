class Solution {
    public int[][] kClosest(int[][] points, int k) {
        int n = points.length;
        int[][] pts = new int[n][];
        for (int i = 0; i < n; i++) pts[i] = new int[]{points[i][0], points[i][1]};
        if (k == n) return pts;
        int lo = 0, hi = n - 1, target = k - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            long pivot = dist(pts[lo + rng.nextInt(hi - lo + 1)]);
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                long d = dist(pts[i]);
                if (d < pivot) {
                    int[] t = pts[lt]; pts[lt] = pts[i]; pts[i] = t;
                    lt++; i++;
                } else if (d > pivot) {
                    int[] t = pts[i]; pts[i] = pts[gt]; pts[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else break;
        }
        return Arrays.copyOf(pts, k);
    }

    private long dist(int[] p) {
        return (long) p[0] * p[0] + (long) p[1] * p[1];
    }
}
