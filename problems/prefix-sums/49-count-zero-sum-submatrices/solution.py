class Solution:
    def countZeroSumSubmatrices(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                freq = {0: 1}
                pref = 0
                for v in col:
                    pref += v
                    cnt = freq.get(pref, 0)
                    total += cnt
                    freq[pref] = cnt + 1
        return total
