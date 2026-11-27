class Solution:
    def maxCellAfter2DAdditions(self, m: int, n: int, updates: List[List[int]]) -> int:
        grid = [[0] * n for _ in range(m)]
        for r1, c1, r2, c2, val in updates:
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    grid[r][c] += val
        return max(max(row) for row in grid)
