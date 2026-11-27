class Solution:
    def trapRainWater(self, heightMap: List[List[int]]) -> int:
        import heapq
        m, n = len(heightMap), len(heightMap[0])
        if m < 3 or n < 3:
            return 0
        visited = [[False] * n for _ in range(m)]
        pq = []
        for r in range(m):
            for c in (0, n - 1):
                heapq.heappush(pq, (heightMap[r][c], r, c))
                visited[r][c] = True
        for c in range(1, n - 1):
            for r in (0, m - 1):
                heapq.heappush(pq, (heightMap[r][c], r, c))
                visited[r][c] = True
        water = 0
        while pq:
            h, r, c = heapq.heappop(pq)
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    water += max(0, h - heightMap[nr][nc])
                    heapq.heappush(pq, (max(h, heightMap[nr][nc]), nr, nc))
        return water
