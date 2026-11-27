class Solution:
    def eventualSafeNodes(self, graph: List[List[int]]) -> List[int]:
        from collections import deque, defaultdict
        n = len(graph)
        rev = defaultdict(list)
        out_degree = [0] * n
        for u in range(n):
            out_degree[u] = len(graph[u])
            for v in graph[u]:
                rev[v].append(u)
        q = deque([i for i in range(n) if out_degree[i] == 0])
        safe = []
        while q:
            node = q.popleft()
            safe.append(node)
            for prev in rev[node]:
                out_degree[prev] -= 1
                if out_degree[prev] == 0:
                    q.append(prev)
        return sorted(safe)
