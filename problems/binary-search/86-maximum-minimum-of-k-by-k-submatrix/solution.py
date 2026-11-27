class Solution:
    def maxMinSubmatrix(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        lo = min(min(row) for row in grid)
        hi = max(max(row) for row in grid)

        def feasible(thresh: int) -> bool:
            pref = [[0] * (n + 1) for _ in range(m + 1)]
            for r in range(m):
                row_g = grid[r]
                row_p = pref[r + 1]
                prev_p = pref[r]
                run = 0
                for c in range(n):
                    if row_g[c] < thresh:
                        run += 1
                    row_p[c + 1] = prev_p[c + 1] + run
            for r in range(k, m + 1):
                for c in range(k, n + 1):
                    bad = pref[r][c] - pref[r - k][c] - pref[r][c - k] + pref[r - k][c - k]
                    if bad == 0:
                        return True
            return False

        while lo < hi:
            mid = lo + (hi - lo + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
