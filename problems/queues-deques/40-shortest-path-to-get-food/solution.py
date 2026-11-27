class Solution:
    def getFood(self, grid: List[List[str]]) -> int:
        from collections import deque
        m, n = len(grid), len(grid[0])
        q = deque()
        seen = set()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '*':
                    q.append((r, c, 0))
                    seen.add((r, c))
                    break
            if q:
                break
        while q:
            r, c, d = q.popleft()
            if grid[r][c] == '#':
                return d
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] != 'X':
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1
