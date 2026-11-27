class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        INF = 10**9
        dp = [[-INF] * n for _ in range(m)]
        ans = -INF
        for i in range(m):
            for j in range(n):
                best = -INF
                for r in range(i):
                    cand = grid[i][j] - grid[r][j]
                    if dp[r][j] > 0:
                        cand += dp[r][j]
                    if cand > best:
                        best = cand
                for c in range(j):
                    cand = grid[i][j] - grid[i][c]
                    if dp[i][c] > 0:
                        cand += dp[i][c]
                    if cand > best:
                        best = cand
                dp[i][j] = best
                if best > ans:
                    ans = best
        return ans
