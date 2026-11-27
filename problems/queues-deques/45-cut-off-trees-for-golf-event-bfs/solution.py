class Solution:
    def cutOffTree(self, forest: List[List[int]]) -> int:
        from collections import deque
        m, n = len(forest), len(forest[0])
        trees = []
        for r in range(m):
            for c in range(n):
                if forest[r][c] > 1:
                    trees.append((forest[r][c], r, c))
        trees.sort()

        def bfs(sr, sc, tr, tc):
            if sr == tr and sc == tc:
                return 0
            q = deque([(sr, sc, 0)])
            seen = {(sr, sc)}
            while q:
                r, c, d = q.popleft()
                if r == tr and c == tc:
                    return d
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and forest[nr][nc] != 0:
                        seen.add((nr, nc))
                        q.append((nr, nc, d + 1))
            return -1

        total_steps = 0
        cr, cc = 0, 0
        for _, tr, tc in trees:
            steps = bfs(cr, cc, tr, tc)
            if steps == -1:
                return -1
            total_steps += steps
            cr, cc = tr, tc
        return total_steps
