class Solution:
    def countAllOnesSubmatrices(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        target = k * k
        ans = 0
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                if pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] == target:
                    ans += 1
        return ans
