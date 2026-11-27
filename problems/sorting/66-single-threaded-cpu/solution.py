class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        n = len(tasks)
        indexed = sorted((tasks[i][0], tasks[i][1], i) for i in range(n))
        heap: List[tuple[int, int]] = []
        res: List[int] = []
        t = 0
        i = 0
        while i < n or heap:
            if not heap and t < indexed[i][0]:
                t = indexed[i][0]
            while i < n and indexed[i][0] <= t:
                heapq.heappush(heap, (indexed[i][1], indexed[i][2]))
                i += 1
            proc, idx = heapq.heappop(heap)
            res.append(idx)
            t += proc
        return res
