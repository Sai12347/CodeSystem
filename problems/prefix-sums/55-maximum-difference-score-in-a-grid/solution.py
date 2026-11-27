class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        INF = 10**9
        col_min = [INF] * n
        ans = -INF
        for i in range(m):
            row_pref = INF
            for j in range(n):
                prev_min = row_pref if row_pref < col_min[j] else col_min[j]
                val = grid[i][j]
                if prev_min < INF:
                    diff = val - prev_min
                    if diff > ans:
                        ans = diff
                cur_min = val if val < prev_min else prev_min
                col_min[j] = cur_min
                row_pref = cur_min
        return ans
