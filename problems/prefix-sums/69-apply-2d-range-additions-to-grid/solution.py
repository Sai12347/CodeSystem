class Solution:
    def apply2DRangeAdditions(self, m: int, n: int, updates: List[List[int]]) -> List[List[int]]:
        diff = [[0] * (n + 1) for _ in range(m + 1)]
        for r1, c1, r2, c2, delta in updates:
            diff[r1][c1] += delta
            diff[r1][c2 + 1] -= delta
            diff[r2 + 1][c1] -= delta
            diff[r2 + 1][c2 + 1] += delta
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += diff[i][j]
                above = res[i - 1][j] if i > 0 else 0
                res[i][j] = above + row_sum
        return res
