class Solution:
    def maxRowPlusColSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        row_sum = [sum(row) for row in grid]
        col_sum = [0] * n
        for r in range(m):
            for c in range(n):
                col_sum[c] += grid[r][c]
        best = -(10**18)
        for r in range(m):
            rs = row_sum[r]
            row = grid[r]
            for c in range(n):
                val = rs + col_sum[c] - row[c]
                if val > best:
                    best = val
        return best
