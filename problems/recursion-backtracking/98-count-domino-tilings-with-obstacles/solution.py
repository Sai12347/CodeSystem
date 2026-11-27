class Solution:
    def countDominoTilings(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        if m < n:
            g = [[grid[r][c] for r in range(m)] for c in range(n)]
            m, n = n, m
        else:
            g = grid

        size = 1 << n
        dp = [0] * size
        dp[0] = 1
        for r in range(m):
            for c in range(n):
                ndp = [0] * size
                bit_c = 1 << c
                bit_next = 1 << (c + 1)
                blocked = g[r][c] == 1
                can_horiz = (c + 1 < n) and (g[r][c + 1] == 0)
                can_vert = (r + 1 < m) and (g[r + 1][c] == 0)
                for mask in range(size):
                    ways = dp[mask]
                    if ways == 0:
                        continue
                    if blocked:
                        if (mask & bit_c) == 0:
                            ndp[mask] += ways
                    elif mask & bit_c:
                        ndp[mask ^ bit_c] += ways
                    else:
                        if can_horiz and (mask & bit_next) == 0:
                            ndp[mask | bit_next] += ways
                        if can_vert:
                            ndp[mask | bit_c] += ways
                dp = ndp
        return dp[0]
