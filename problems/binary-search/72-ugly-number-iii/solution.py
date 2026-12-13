class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)

        lo, hi = 1, min(2_000_000_000, n * min(a, b, c))
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = mid // a + mid // b + mid // c - mid // ab - mid // bc - mid // ac + mid // abc
            if cnt >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo
