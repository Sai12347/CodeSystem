class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
        n = len(grid[0])
        col_sum = [0] * n
        ans = 0
        for row in grid:
            running = 0
            for j, val in enumerate(row):
                col_sum[j] += val
                running += col_sum[j]
                if running <= k:
                    ans += 1
        return ans
