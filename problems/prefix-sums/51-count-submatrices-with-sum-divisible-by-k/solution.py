class Solution:
    def countSubmatricesDivisibleByK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                freq = {0: 1}
                rem = 0
                for v in col:
                    rem = (rem + v) % k
                    cnt = freq.get(rem, 0)
                    total += cnt
                    freq[rem] = cnt + 1
        return total
