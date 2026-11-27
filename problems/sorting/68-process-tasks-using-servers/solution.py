class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        free = [(w, i) for i, w in enumerate(servers)]
        heapq.heapify(free)
        busy: List[tuple[int, int, int]] = []
        ans: List[int] = []
        t = 0
        for j, dur in enumerate(tasks):
            if j > t:
                t = j
            if not free and busy[0][0] > t:
                t = busy[0][0]
            while busy and busy[0][0] <= t:
                _, w, idx = heapq.heappop(busy)
                heapq.heappush(free, (w, idx))
            w, idx = heapq.heappop(free)
            ans.append(idx)
            heapq.heappush(busy, (t + dur, w, idx))
        return ans
