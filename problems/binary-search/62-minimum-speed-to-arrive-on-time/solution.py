class Solution:
    def minSpeedOnTime(self, dist: List[int], hour: float) -> int:
        n = len(dist)
        hour100 = round(hour * 100)
        if hour100 <= (n - 1) * 100:
            return -1

        def can(speed: int) -> bool:
            full_hours = 0
            for i in range(n - 1):
                full_hours += (dist[i] + speed - 1) // speed
            rem100 = hour100 - full_hours * 100
            if rem100 <= 0:
                return False
            return dist[-1] * 100 <= rem100 * speed

        lo, hi = 1, 10_000_000
        if not can(hi):
            return -1
        while lo < hi:
            mid = (lo + hi) // 2
            if can(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
