class Solution:
    def minimumFuelCost(self, roads: List[List[int]], seats: int) -> int:
        n = len(roads) + 1
        if n <= 1:
            return 0
        from collections import deque, defaultdict
        import math
        graph = defaultdict(set)
        for u, v in roads:
            graph[u].add(v)
            graph[v].add(u)
        degree = [len(graph[i]) for i in range(n)]
        q = deque([i for i in range(1, n) if degree[i] == 1])
        people = [1] * n
        fuel = 0
        while q:
            node = q.popleft()
            cars = math.ceil(people[node] / seats)
            fuel += cars
            parent = graph[node].pop()
            graph[parent].remove(node)
            people[parent] += people[node]
            degree[parent] -= 1
            if parent != 0 and degree[parent] == 1:
                q.append(parent)
        return fuel
