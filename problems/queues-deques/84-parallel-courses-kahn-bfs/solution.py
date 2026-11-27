class Solution:
    def minimumSemesters(self, n: int, relations: List[List[int]]) -> int:
        from collections import deque, defaultdict
        in_degree = [0] * (n + 1)
        graph = defaultdict(list)
        for u, v in relations:
            graph[u].append(v)
            in_degree[v] += 1
        q = deque([i for i in range(1, n + 1) if in_degree[i] == 0])
        semesters = 0
        taken = 0
        while q:
            semesters += 1
            for _ in range(len(q)):
                node = q.popleft()
                taken += 1
                for nxt in graph[node]:
                    in_degree[nxt] -= 1
                    if in_degree[nxt] == 0:
                        q.append(nxt)
        return semesters if taken == n else -1
