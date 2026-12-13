class Solution {
    public int nthMagicalNumber(int n, int a, int b) {
        long MOD = 1_000_000_007L;
        long L = (long) a / gcd(a, b) * b;
        long lo = Math.min(a, b);
        long hi = (long) n * lo;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (mid / a + mid / b - mid / L >= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) (lo % MOD);
    }
    private long gcd(long x, long y) {
        while (y != 0L) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }
}
