class Solution:
    def minimumMoves(self, grid: List[List[int]]) -> int:
        zeros = []
        sources = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    sources.extend([(r, c)] * (grid[r][c] - 1))
        k = len(zeros)
        INF = 10**9
        dp = [INF] * (1 << k)
        dp[0] = 0
        for mask in range(1 << k):
            if dp[mask] == INF:
                continue
            i = mask.bit_count()
            if i == k:
                continue
            zr, zc = zeros[i]
            for j in range(k):
                if not (mask & (1 << j)):
                    sr, sc = sources[j]
                    cand = dp[mask] + abs(zr - sr) + abs(zc - sc)
                    if cand < dp[mask | (1 << j)]:
                        dp[mask | (1 << j)] = cand
        return dp[(1 << k) - 1]
