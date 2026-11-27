class Solution:
    def repairCars(self, ranks: List[int], cars: int) -> int:
        if len(ranks) == 1:
            return ranks[0] * cars * cars
        pq = [(r, r, 1) for r in ranks]
        heapq.heapify(pq)
        ans = 0
        for _ in range(cars):
            t, r, k = heapq.heappop(pq)
            ans = t
            nk = k + 1
            heapq.heappush(pq, (r * nk * nk, r, nk))
        return ans
