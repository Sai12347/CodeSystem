class Solution:
    def longestConsecutivePath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cells = sorted(((grid[r][c], r, c) for r in range(m) for c in range(n)), reverse=True)
        dp = [[1] * n for _ in range(m)]
        ans = 1
        for val, r, c in cells:
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == val + 1:
                    if dp[nr][nc] + 1 > dp[r][c]:
                        dp[r][c] = dp[nr][nc] + 1
            if dp[r][c] > ans:
                ans = dp[r][c]
        return ans
