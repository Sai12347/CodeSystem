class Solution:
    def countSubmatricesWithAverage(self, grid: List[List[int]], k: int, threshold: int) -> int:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        target = k * k * threshold
        ans = 0
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                if pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] >= target:
                    ans += 1
        return ans
