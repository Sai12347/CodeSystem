class Solution:
    def largestSquareAtLeastK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        best = 0
        for r in range(1, m + 1):
            for c in range(1, n + 1):
                if grid[r - 1][c - 1] >= k:
                    val = 1 + min(dp[r - 1][c], dp[r][c - 1], dp[r - 1][c - 1])
                    dp[r][c] = val
                    if val > best:
                        best = val
        return best
