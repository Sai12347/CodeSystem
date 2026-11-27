class Solution:
    def maxSubmatrixWindow(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        rows = m - k + 1
        cols = n - k + 1
        res = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                best = -10**18
                for dr in range(k):
                    row = grid[r + dr]
                    for dc in range(k):
                        v = row[c + dc]
                        if v > best:
                            best = v
                res[r][c] = best
        return res
