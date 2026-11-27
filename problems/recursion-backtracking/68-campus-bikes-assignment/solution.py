class Solution:
    def assignBikes(self, workers: List[List[int]], bikes: List[List[int]]) -> int:
        n = len(workers)
        m = len(bikes)
        dist = [
            [abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1]) for j in range(m)]
            for i in range(n)
        ]
        INF = 10**9
        dp = [INF] * (1 << m)
        dp[0] = 0
        ans = INF
        for mask in range(1 << m):
            w = mask.bit_count()
            if w > n or dp[mask] == INF:
                continue
            if w == n:
                if dp[mask] < ans:
                    ans = dp[mask]
                continue
            base = dp[mask]
            row = dist[w]
            for b in range(m):
                if not (mask & (1 << b)):
                    nmask = mask | (1 << b)
                    cand = base + row[b]
                    if cand < dp[nmask]:
                        dp[nmask] = cand
        return ans
