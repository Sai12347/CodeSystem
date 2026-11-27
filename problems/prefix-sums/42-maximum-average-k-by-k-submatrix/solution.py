class Solution:
    def maxAverageSubmatrix(self, grid: List[List[int]], k: int) -> float:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        best = -(10**18)
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]
                if s > best:
                    best = s
        return best / (k * k)
