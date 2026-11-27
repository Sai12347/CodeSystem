class Solution:
    def maximumMinimumPath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        best = [[-1] * n for _ in range(m)]
        best[0][0] = grid[0][0]
        pq = [(-grid[0][0], 0, 0)]
        while pq:
            neg_v, r, c = heapq.heappop(pq)
            v = -neg_v
            if r == m - 1 and c == n - 1:
                return v
            if v < best[r][c]:
                continue
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    nv = v if v <= grid[nr][nc] else grid[nr][nc]
                    if nv > best[nr][nc]:
                        best[nr][nc] = nv
                        heapq.heappush(pq, (-nv, nr, nc))
        return best[m - 1][n - 1]
