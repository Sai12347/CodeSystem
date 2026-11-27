class Solution:
    def longestConsecutivePath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        memo = [[0] * n for _ in range(m)]

        def dfs(r: int, c: int) -> int:
            if memo[r][c]:
                return memo[r][c]
            target = grid[r][c] + 1
            best = 1
            if r > 0 and grid[r - 1][c] == target:
                best = max(best, 1 + dfs(r - 1, c))
            if r + 1 < m and grid[r + 1][c] == target:
                best = max(best, 1 + dfs(r + 1, c))
            if c > 0 and grid[r][c - 1] == target:
                best = max(best, 1 + dfs(r, c - 1))
            if c + 1 < n and grid[r][c + 1] == target:
                best = max(best, 1 + dfs(r, c + 1))
            memo[r][c] = best
            return best

        ans = 0
        for r in range(m):
            for c in range(n):
                v = dfs(r, c)
                if v > ans:
                    ans = v
        return ans
