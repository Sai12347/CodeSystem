class Solution:
    def minThresholdPath(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dist = [[10**18] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        pq = [(grid[0][0], 0, 0)]
        while pq:
            d, r, c = heapq.heappop(pq)
            if r == m - 1 and c == n - 1:
                return d
            if d > dist[r][c]:
                continue
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    nd = d if d >= grid[nr][nc] else grid[nr][nc]
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        heapq.heappush(pq, (nd, nr, nc))
        return dist[m - 1][n - 1]
