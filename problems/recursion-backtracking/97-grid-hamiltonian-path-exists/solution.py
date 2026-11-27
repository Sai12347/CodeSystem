class Solution:
    def hasGridHamiltonianPath(self, grid: List[List[int]]) -> bool:
        m, n = len(grid), len(grid[0])
        cells: list[tuple[int, int]] = []
        id_map = [[-1] * n for _ in range(m)]
        even_cnt = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    id_map[r][c] = len(cells)
                    cells.append((r, c))
                    if (r + c) % 2 == 0:
                        even_cnt += 1

        total = len(cells)
        if total == 1:
            return True
        if even_cnt != (total + 1) // 2:
            return False

        adj: list[list[int]] = [[] for _ in range(total)]
        for u, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and id_map[nr][nc] != -1:
                    adj[u].append(id_map[nr][nc])

        # Connectivity check from 0
        seen = [False] * total
        q = deque([0])
        seen[0] = True
        reached = 0
        while q:
            u = q.popleft()
            reached += 1
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    q.append(v)
        if reached != total:
            return False

        deg = [len(adj[u]) for u in range(total)]
        visited = [False] * total
        visited[0] = True
        for w in adj[0]:
            deg[w] -= 1
        if total >= 3 and any(not visited[u] and deg[u] == 0 for u in range(total)):
            return False

        def dfs(u: int, count: int) -> bool:
            if count == total:
                return True
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    dead = False
                    for w in adj[v]:
                        if not visited[w]:
                            deg[w] -= 1
                            if deg[w] == 0:
                                dead = True
                    if count + 1 == total:
                        return True
                    if not (dead and count + 1 <= total - 2):
                        if dfs(v, count + 1):
                            return True
                    for w in adj[v]:
                        if not visited[w]:
                            deg[w] += 1
                    visited[v] = False
            return False

        return dfs(0, 1)
