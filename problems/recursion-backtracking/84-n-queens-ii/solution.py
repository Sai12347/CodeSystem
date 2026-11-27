class Solution:
    def totalNQueens(self, n: int) -> int:
        all_mask = (1 << n) - 1

        def dfs(cols: int, d1: int, d2: int) -> int:
            if cols == all_mask:
                return 1
            count = 0
            avail = all_mask & ~(cols | d1 | d2)
            while avail:
                bit = avail & -avail
                avail ^= bit
                count += dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1)
            return count

        return dfs(0, 0, 0)
