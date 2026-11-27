class Solution:
    def maxSumRectangle(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        best = grid[0][0]
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                cur = 0
                for c in range(n):
                    col[c] += row[c]
                    v = col[c]
                    if c == 0 or cur < 0:
                        cur = v
                    else:
                        cur += v
                    if cur > best:
                        best = cur
        return best
