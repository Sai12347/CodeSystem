class Solution:
    def maxDistanceToWater(self, grid: List[List[int]]) -> int:
        from collections import deque
        n = len(grid)
        q = deque()
        water_count = 0
        land_count = 0
        dist = [[-1] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    water_count += 1
                    dist[r][c] = 0
                    q.append((r, c))
                else:
                    land_count += 1
        if water_count == 0 or land_count == 0:
            return -1
        max_d = 0
        while q:
            r, c = q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    if grid[nr][nc] == 1:
                        max_d = max(max_d, dist[nr][nc])
                    q.append((nr, nc))
        return max_d
