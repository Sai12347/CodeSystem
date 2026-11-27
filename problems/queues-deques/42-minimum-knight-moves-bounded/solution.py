class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        from collections import deque
        x, y = abs(x), abs(y)
        q = deque([(0, 0, 0)])
        seen = {(0, 0)}
        while q:
            cx, cy, d = q.popleft()
            if cx == x and cy == y:
                return d
            for dx, dy in [(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]:
                nx, ny = cx + dx, cy + dy
                if nx >= -2 and ny >= -2 and nx <= x + 4 and ny <= y + 4:
                    if (nx, ny) not in seen:
                        seen.add((nx, ny))
                        q.append((nx, ny, d + 1))
        return -1
