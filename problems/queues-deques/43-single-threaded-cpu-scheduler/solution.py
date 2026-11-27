class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        import heapq
        n = len(tasks)
        events = sorted([(tasks[i][0], tasks[i][1], i) for i in range(n)])
        pq = []
        res = []
        i = 0
        curr_time = 0
        while len(res) < n:
            if not pq and curr_time < events[i][0]:
                curr_time = events[i][0]
            while i < n and events[i][0] <= curr_time:
                heapq.heappush(pq, (events[i][1], events[i][2]))
                i += 1
            duration, idx = heapq.heappop(pq)
            curr_time += duration
            res.append(idx)
        return res
