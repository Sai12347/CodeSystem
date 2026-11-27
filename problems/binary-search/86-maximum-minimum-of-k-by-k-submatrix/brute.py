class Solution:
    def maxMinSubmatrix(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        ans = -10**18
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                cur = min(grid[i][j] for i in range(r, r + k) for j in range(c, c + k))
                if cur > ans:
                    ans = cur
        return ans
