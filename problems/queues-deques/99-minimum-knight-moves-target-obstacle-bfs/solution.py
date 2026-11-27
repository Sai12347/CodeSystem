class Solution:
    def minKnightMovesWithObstacles(self, n: int, start: List[int], target: List[int], obstacles: List[List[int]]) -> int:
        from collections import deque
        sr, sc = start[0], start[1]
        tr, tc = target[0], target[1]
        if sr == tr and sc == tc:
            return 0
        blocked = {(r, c) for r, c in obstacles}
        q = deque([(sr, sc, 0)])
        seen = {(sr, sc)}
        dirs = [(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
        while q:
            r, c, d = q.popleft()
            if r == tr and c == tc:
                return d
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in blocked and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1
