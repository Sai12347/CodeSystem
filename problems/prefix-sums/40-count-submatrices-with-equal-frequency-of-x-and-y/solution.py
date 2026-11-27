class Solution:
    def numberOfSubmatrices(self, grid: List[str]) -> int:
        n = len(grid[0])
        col_x = [0] * n
        col_y = [0] * n
        ans = 0
        for row in grid:
            rx = 0
            ry = 0
            for j, ch in enumerate(row):
                if ch == "X":
                    col_x[j] += 1
                elif ch == "Y":
                    col_y[j] += 1
                rx += col_x[j]
                ry += col_y[j]
                if rx > 0 and rx == ry:
                    ans += 1
        return ans
