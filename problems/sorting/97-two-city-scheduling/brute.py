class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        m = len(costs)
        half = m // 2
        if m <= 80:
            INF = 10**18
            dp = [INF] * (half + 1)
            dp[0] = 0
            for a, b in costs:
                ndp = [INF] * (half + 1)
                for k in range(half + 1):
                    if dp[k] == INF:
                        continue
                    if k + 1 <= half:
                        ndp[k + 1] = min(ndp[k + 1], dp[k] + a)
                    ndp[k] = min(ndp[k], dp[k] + b)
                dp = ndp
            return dp[half]
        base = sum(b for _, b in costs)
        deltas = heapq.nsmallest(half, (a - b for a, b in costs))
        return base + sum(deltas)
