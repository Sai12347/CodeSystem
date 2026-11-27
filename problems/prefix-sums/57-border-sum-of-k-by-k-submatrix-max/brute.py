class Solution:
    def maxBorderSumKByK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        best = None
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                s = 0
                for j in range(c, c + k):
                    s += grid[r][j] + grid[r + k - 1][j]
                for i in range(r + 1, r + k - 1):
                    s += grid[i][c] + grid[i][c + k - 1]
                if best is None or s > best:
                    best = s
        return best
