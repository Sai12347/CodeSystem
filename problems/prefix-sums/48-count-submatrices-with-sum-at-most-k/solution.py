class Solution:
    def countSubmatricesAtMostK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                left = 0
                cur = 0
                for right in range(n):
                    cur += col[right]
                    while cur > k:
                        cur -= col[left]
                        left += 1
                    total += right - left + 1
        return total
