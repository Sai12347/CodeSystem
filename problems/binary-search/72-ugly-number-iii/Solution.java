class Solution {
    public int nthUglyNumber(int n, int a, int b, int c) {
        long cap = 2_000_000_000L;
        long ab = lcmCap(a, b, cap);
        long bc = lcmCap(b, c, cap);
        long ac = lcmCap(a, c, cap);
        long abc = lcmCap(ab, c, cap);

        long lo = 1L;
        long minVal = Math.min(a, Math.min(b, c));
        long hi = Math.min(cap, (long) n * minVal);
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = mid / a + mid / b + mid / c
                    - mid / ab - mid / bc - mid / ac
                    + mid / abc;
            if (cnt >= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;
    }
    private long gcd(long x, long y) {
        while (y != 0L) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }

    private long lcmCap(long x, long y, long cap) {
        if (x > cap || y > cap) {
            return cap + 1L;
        }
        long t = x / gcd(x, y);
        if (t > cap / y) {
            return cap + 1L;
        }
        return t * y;
    }
}
