class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        from collections import deque
        n = len(graph)
        res = []
        q = deque([[0]])
        while q:
            path = q.popleft()
            node = path[-1]
            if node == n - 1:
                res.append(path)
            else:
                for nxt in graph[node]:
                    q.append(path + [nxt])
        return res
