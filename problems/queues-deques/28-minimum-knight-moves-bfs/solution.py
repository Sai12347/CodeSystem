class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        x, y = abs(x), abs(y)
        from collections import deque
        q = deque([(0, 0, 0)])
        seen = {(0, 0)}
        dirs = [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]
        while q:
            r, c, steps = q.popleft()
            if r == x and c == y:
                return steps
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if (nr, nc) not in seen and -2 <= nr <= x + 2 and -2 <= nc <= y + 2:
                    seen.add((nr, nc))
                    q.append((nr, nc, steps + 1))
        return -1
