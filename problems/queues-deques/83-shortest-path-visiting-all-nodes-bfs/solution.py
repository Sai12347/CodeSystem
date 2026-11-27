class Solution:
    def shortestPathLength(self, graph: List[List[int]]) -> int:
        from collections import deque
        n = len(graph)
        if n <= 1:
            return 0
        target = (1 << n) - 1
        q = deque()
        seen = set()
        for i in range(n):
            mask = 1 << i
            q.append((i, mask, 0))
            seen.add((i, mask))
        while q:
            node, mask, d = q.popleft()
            if mask == target:
                return d
            for nxt in graph[node]:
                nxt_mask = mask | (1 << nxt)
                if (nxt, nxt_mask) not in seen:
                    seen.add((nxt, nxt_mask))
                    q.append((nxt, nxt_mask, d + 1))
        return 0
