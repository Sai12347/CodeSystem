class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        MOD = 1_000_000_007
        L = math.lcm(a, b)
        lo = min(a, b)
        hi = n * lo
        while lo < hi:
            mid = (lo + hi) // 2
            if mid // a + mid // b - mid // L >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo % MOD
