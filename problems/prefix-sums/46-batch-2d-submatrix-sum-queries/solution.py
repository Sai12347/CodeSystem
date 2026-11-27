class Solution:
    def submatrixSumQueries(self, grid: List[List[int]], queries: List[List[int]]) -> List[int]:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        res = []
        for r1, c1, r2, c2 in queries:
            res.append(pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1])
        return res
