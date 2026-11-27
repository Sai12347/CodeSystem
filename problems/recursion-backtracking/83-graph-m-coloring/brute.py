class Solution:
    def canColorGraph(self, n: int, edges: List[List[int]], m: int) -> bool:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        order = sorted(range(n), key=lambda u: -len(adj[u]))
        color = [-1] * n

        def bt(idx: int, used: int) -> bool:
            if idx == n:
                return True
            u = order[idx]
            for c in range(min(m, used + 1)):
                if all(color[nb] != c for nb in adj[u]):
                    color[u] = c
                    if bt(idx + 1, max(used, c + 1)):
                        return True
                    color[u] = -1
            return False

        return bt(0, 0)
