class Solution:
    def getMaximumGold(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        comp_id = [[-1] * n for _ in range(m)]
        comp_sum: list[int] = []

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0 and comp_id[r][c] == -1:
                    cid = len(comp_sum)
                    q = deque([(r, c)])
                    comp_id[r][c] = cid
                    s = 0
                    while q:
                        x, y = q.popleft()
                        s += grid[x][y]
                        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] > 0 and comp_id[nx][ny] == -1:
                                comp_id[nx][ny] = cid
                                q.append((nx, ny))
                    comp_sum.append(s)

        if not comp_sum:
            return 0
        max_possible = max(comp_sum)
        best = 0

        def dfs(r: int, c: int, cur: int, cap: int) -> None:
            nonlocal best
            val = grid[r][c]
            cur += val
            if cur > best:
                best = cur
            if best == cap:
                return
            grid[r][c] = 0
            if r > 0 and grid[r - 1][c] > 0:
                dfs(r - 1, c, cur, cap)
            if r + 1 < m and grid[r + 1][c] > 0 and best < cap:
                dfs(r + 1, c, cur, cap)
            if c > 0 and grid[r][c - 1] > 0 and best < cap:
                dfs(r, c - 1, cur, cap)
            if c + 1 < n and grid[r][c + 1] > 0 and best < cap:
                dfs(r, c + 1, cur, cap)
            grid[r][c] = val

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0:
                    cap = comp_sum[comp_id[r][c]]
                    if cap > best:
                        dfs(r, c, 0, cap)
                        if best == max_possible:
                            return best
        return best
