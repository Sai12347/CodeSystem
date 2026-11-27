class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: List[List[int]]) -> int:
        n = len(stations)
        dp = [startFuel] + [-1] * n
        for i, (pos, cap) in enumerate(stations):
            for t in range(i, -1, -1):
                if dp[t] >= pos:
                    if dp[t] + cap > dp[t + 1]:
                        dp[t + 1] = dp[t] + cap
        for t in range(n + 1):
            if dp[t] >= target:
                return t
        return -1
