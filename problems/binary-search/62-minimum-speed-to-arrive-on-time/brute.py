class Solution:
    def minSpeedOnTime(self, dist: List[int], hour: float) -> int:
        from fractions import Fraction
        n = len(dist)
        lim = Fraction(round(hour * 100), 100)
        if lim <= n - 1:
            return -1
        def ok(s):
            t = sum((dist[i] + s - 1) // s for i in range(n - 1)) + Fraction(dist[-1], s)
            return t <= lim
        lo, hi = 1, 10_000_000
        if not ok(hi):
            return -1
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
