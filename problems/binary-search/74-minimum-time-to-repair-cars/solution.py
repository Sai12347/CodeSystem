class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        lo = 1
        hi = min(ranks) * cars * cars
        while lo < hi:
            mid = (lo + hi) // 2
            done = 0
            for r in ranks:
                done += math.isqrt(mid // r)
                if done >= cars:
                    break
            if done >= cars:
                hi = mid
            else:
                lo = mid + 1
        return lo
