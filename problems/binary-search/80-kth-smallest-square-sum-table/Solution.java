class Solution {
    public long kthSmallestSquareSum(int m, int n, long k) {
        if (m > n) {
            int tmp = m;
            m = n;
            n = tmp;
        }
        long lo = 2L;
        long hi = (long) m * m + (long) n * n;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int j = n;
            for (int i = 1; i <= m; i++) {
                long i2 = (long) i * i;
                while (j >= 1 && i2 + (long) j * j > mid) {
                    j--;
                }
                if (j == 0) {
                    break;
                }
                cnt += j;
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;
    }
}
