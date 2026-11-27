class Solution:
    def countCoveredCells(self, m: int, n: int, rects: List[List[int]], k: int) -> int:
        grid = [[0] * n for _ in range(m)]
        for r1, c1, r2, c2 in rects:
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    grid[r][c] += 1
        return sum(1 for row in grid for v in row if v >= k)
