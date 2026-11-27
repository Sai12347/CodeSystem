class Solution:
    def maxBorderSumKByK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum

        def rect(r1: int, c1: int, r2: int, c2: int) -> int:
            return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]

        best = None
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                s = rect(r, c, r + k - 1, c + k - 1)
                if k >= 3:
                    s -= rect(r + 1, c + 1, r + k - 2, c + k - 2)
                if best is None or s > best:
                    best = s
        return best
