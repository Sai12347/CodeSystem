class Solution:
    def largestSquareAtLeastK(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            row_g = grid[r]
            row_p = pref[r + 1]
            prev_p = pref[r]
            run = 0
            for c in range(n):
                if row_g[c] < k:
                    run += 1
                row_p[c + 1] = prev_p[c + 1] + run

        def exists(side: int) -> bool:
            if side == 0:
                return True
            for r in range(side, m + 1):
                for c in range(side, n + 1):
                    if pref[r][c] - pref[r - side][c] - pref[r][c - side] + pref[r - side][c - side] == 0:
                        return True
            return False

        lo, hi = 0, min(m, n)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if exists(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
