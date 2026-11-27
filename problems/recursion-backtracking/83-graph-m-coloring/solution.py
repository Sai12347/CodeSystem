class Solution:
    def canColorGraph(self, n: int, edges: List[List[int]], m: int) -> bool:
        adj = [0] * n
        deg = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        for i in range(n):
            deg[i] = adj[i].bit_count()

        if m >= n or not edges:
            return True
        if m == 1:
            return False

        color = [-1] * n
        adj_list = [[v for v in range(n) if (adj[u] >> v) & 1] for u in range(n)]
        used_mask = [0] * n

        def dfs(colored: int, max_used: int) -> bool:
            if colored == n:
                return True
            best_u = -1
            best_sat = -1
            best_deg = -1
            for u in range(n):
                if color[u] == -1:
                    sat = used_mask[u].bit_count()
                    if sat >= m:
                        return False
                    if sat > best_sat or (sat == best_sat and deg[u] > best_deg):
                        best_sat = sat
                        best_deg = deg[u]
                        best_u = u

            limit = min(m, max_used + 1)
            for c in range(limit):
                if (used_mask[best_u] >> c) & 1:
                    continue
                color[best_u] = c
                changed = []
                bit = 1 << c
                ok = True
                for nb in adj_list[best_u]:
                    if color[nb] == -1 and not (used_mask[nb] & bit):
                        used_mask[nb] |= bit
                        changed.append(nb)
                        if used_mask[nb].bit_count() == m:
                            ok = False
                            break
                if ok and dfs(colored + 1, max(max_used, c + 1)):
                    return True
                for nb in changed:
                    used_mask[nb] ^= bit
                color[best_u] = -1
            return False

        return dfs(0, 0)
