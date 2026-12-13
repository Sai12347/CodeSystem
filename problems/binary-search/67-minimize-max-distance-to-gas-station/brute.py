class Solution:
    def minmaxGasDist(self, stations: List[int], k: int) -> float:
        pq = [(-(stations[i + 1] - stations[i]), stations[i + 1] - stations[i], 1) for i in range(len(stations) - 1)]
        heapq.heapify(pq)
        for _ in range(k):
            _, gap, parts = heapq.heappop(pq)
            parts += 1
            heapq.heappush(pq, (-gap / parts, gap, parts))
        return -pq[0][0]
