class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        grid = [[1] * n for _ in range(n)]
        for r, c in mines:
            grid[r][c] = 0
        ans = 0
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    continue
                k = 1
                while (
                    r - k >= 0 and r + k < n and c - k >= 0 and c + k < n
                    and grid[r - k][c] and grid[r + k][c] and grid[r][c - k] and grid[r][c + k]
                ):
                    k += 1
                if k > ans:
                    ans = k
        return ans
