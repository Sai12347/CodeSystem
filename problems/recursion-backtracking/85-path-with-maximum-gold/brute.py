class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        best = 0

        def bt(r: int, c: int, vis: set[tuple[int, int]], acc: int) -> None:
            nonlocal best
            if acc > best:
                best = acc
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0 and (nr, nc) not in vis:
                    vis.add((nr, nc))
                    bt(nr, nc, vis, acc + grid[nr][nc])
                    vis.remove((nr, nc))

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0:
                    bt(r, c, {(r, c)}, grid[r][c])
        return best
