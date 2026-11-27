class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        import heapq
        from collections import defaultdict
        in_degree = [0] * numCourses
        graph = defaultdict(list)
        for dest, src in prerequisites:
            graph[src].append(dest)
            in_degree[dest] += 1
        pq = [i for i in range(numCourses) if in_degree[i] == 0]
        heapq.heapify(pq)
        order = []
        while pq:
            node = heapq.heappop(pq)
            order.append(node)
            for nxt in graph[node]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    heapq.heappush(pq, nxt)
        return order if len(order) == numCourses else []
