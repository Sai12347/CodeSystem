class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        sr = sc = 0
        need = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    need += 1
                    if grid[r][c] == 1:
                        sr, sc = r, c

        def dfs(r: int, c: int, rem: int) -> int:
            if grid[r][c] == 2:
                return 1 if rem == 1 else 0
            if rem == 1:
                return 0
            saved = grid[r][c]
            grid[r][c] = -1
            ans = 0
            if r > 0 and grid[r - 1][c] != -1:
                ans += dfs(r - 1, c, rem - 1)
            if r + 1 < m and grid[r + 1][c] != -1:
                ans += dfs(r + 1, c, rem - 1)
            if c > 0 and grid[r][c - 1] != -1:
                ans += dfs(r, c - 1, rem - 1)
            if c + 1 < n and grid[r][c + 1] != -1:
                ans += dfs(r, c + 1, rem - 1)
            grid[r][c] = saved
            return ans

        return dfs(sr, sc, need)
