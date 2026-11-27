class Solution:
    def maxSumSquareSubmatrix(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        best = -(10**18)
        for r in range(m):
            for c in range(n):
                max_s = min(m - r, n - c)
                for s in range(1, max_s + 1):
                    sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c]
                    if sq <= k and sq > best:
                        best = sq
        return best
