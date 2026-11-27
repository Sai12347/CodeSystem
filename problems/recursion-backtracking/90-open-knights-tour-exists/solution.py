class Solution:
    def hasOpenKnightsTour(self, rows: int, cols: int, startRow: int, startCol: int) -> bool:
        total = rows * cols
        if total == 1:
            return True
        if total % 2 == 1 and (startRow + startCol) % 2 == 1:
            return False

        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        adj: list[list[int]] = [[] for _ in range(total)]
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        adj[u].append(nr * cols + nc)

        deg = [len(adj[u]) for u in range(total)]
        if any(d == 0 for d in deg):
            return False

        start = startRow * cols + startCol
        visited = [False] * total
        visited[start] = True
        for w in adj[start]:
            deg[w] -= 1
        if total >= 3 and any(not visited[u] and deg[u] == 0 for u in range(total)):
            return False

        def dfs(u: int, count: int) -> bool:
            if count == total:
                return True
            cands = [v for v in adj[u] if not visited[v]]
            cands.sort(key=lambda v: deg[v])
            for v in cands:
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

        return dfs(start, 1)
