class Solution:
    def minFlips(self, mat: List[List[int]]) -> int:
        from collections import deque
        m, n = len(mat), len(mat[0])
        start = 0
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 1:
                    start |= 1 << (r * n + c)
        if start == 0:
            return 0
        q = deque([(start, 0)])
        seen = {start}
        while q:
            state, steps = q.popleft()
            if state == 0:
                return steps
            for r in range(m):
                for c in range(n):
                    nxt = state
                    for dr, dc in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n:
                            nxt ^= 1 << (nr * n + nc)
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append((nxt, steps + 1))
        return -1
