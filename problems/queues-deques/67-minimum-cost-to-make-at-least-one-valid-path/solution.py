class Solution:
    def minCost(self, grid: List[List[int]]) -> int:
        from collections import deque
        m, n = len(grid), len(grid[0])
        dist = [[float('inf')] * n for _ in range(m)]
        dist[0][0] = 0
        q = deque([(0, 0, 0)])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # 1: right, 2: left, 3: down, 4: up
        while q:
            r, c, d = q.popleft()
            if r == m - 1 and c == n - 1:
                return d
            if d > dist[r][c]:
                continue
            sign = grid[r][c]
            for idx, (dr, dc) in enumerate(dirs, start=1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    cost = 0 if sign == idx else 1
                    if dist[r][c] + cost < dist[nr][nc]:
                        dist[nr][nc] = dist[r][c] + cost
                        if cost == 0:
                            q.appendleft((nr, nc, dist[nr][nc]))
                        else:
                            q.append((nr, nc, dist[nr][nc]))
        return dist[m - 1][n - 1]
