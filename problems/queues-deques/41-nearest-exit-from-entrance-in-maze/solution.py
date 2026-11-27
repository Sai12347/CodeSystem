class Solution:
    def nearestExit(self, maze: List[List[str]], entrance: List[int]) -> int:
        from collections import deque
        m, n = len(maze), len(maze[0])
        er, ec = entrance[0], entrance[1]
        q = deque([(er, ec, 0)])
        seen = {(er, ec)}
        while q:
            r, c, d = q.popleft()
            if (r == 0 or r == m - 1 or c == 0 or c == n - 1) and (r != er or c != ec):
                return d
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and maze[nr][nc] == '.' and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1
