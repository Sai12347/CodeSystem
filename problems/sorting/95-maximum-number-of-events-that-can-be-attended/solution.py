class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        arr = sorted(events, key=lambda e: e[0])
        n = len(arr)
        heap = []
        i = 0
        day = 0
        attended = 0
        while i < n or heap:
            if not heap:
                day = arr[i][0]
            while i < n and arr[i][0] <= day:
                heapq.heappush(heap, arr[i][1])
                i += 1
            while heap and heap[0] < day:
                heapq.heappop(heap)
            if heap:
                heapq.heappop(heap)
                attended += 1
                day += 1
        return attended
