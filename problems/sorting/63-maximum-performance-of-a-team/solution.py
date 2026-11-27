class Solution:
    def maxPerformance(self, n: int, speed: List[int], efficiency: List[int], k: int) -> int:
        MOD = 10**9 + 7
        engineers = sorted(zip(efficiency, speed), reverse=True)
        min_heap: List[int] = []
        speed_sum = 0
        best = 0
        for eff, spd in engineers:
            if len(min_heap) == k:
                speed_sum -= heapq.heappop(min_heap)
            heapq.heappush(min_heap, spd)
            speed_sum += spd
            perf = speed_sum * eff
            if perf > best:
                best = perf
        return best % MOD
