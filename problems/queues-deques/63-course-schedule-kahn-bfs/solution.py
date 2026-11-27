class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        from collections import deque, defaultdict
        in_degree = [0] * numCourses
        graph = defaultdict(list)
        for dest, src in prerequisites:
            graph[src].append(dest)
            in_degree[dest] += 1
        q = deque([i for i in range(numCourses) if in_degree[i] == 0])
        count = 0
        while q:
            node = q.popleft()
            count += 1
            for nxt in graph[node]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    q.append(nxt)
        return count == numCourses
