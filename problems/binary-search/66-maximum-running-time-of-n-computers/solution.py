class Solution:
    def maxRunTime(self, n: int, batteries: List[int]) -> int:
        lo, hi = 1, sum(batteries) // n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            power = 0
            need = n * mid
            for b in batteries:
                power += b if b < mid else mid
                if power >= need:
                    break
            if power >= need:
                lo = mid
            else:
                hi = mid - 1
        return lo
