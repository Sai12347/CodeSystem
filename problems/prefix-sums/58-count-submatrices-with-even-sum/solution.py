class Solution:
    def countEvenSumSubmatrices(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col_par = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                even_cnt = 1
                odd_cnt = 0
                pref = 0
                for c in range(n):
                    col_par[c] ^= row[c] & 1
                    pref ^= col_par[c]
                    if pref == 0:
                        total += even_cnt
                        even_cnt += 1
                    else:
                        total += odd_cnt
                        odd_cnt += 1
        return total
