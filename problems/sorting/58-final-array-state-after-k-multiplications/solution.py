class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        res = [int(x) for x in nums]
        heap = [(res[i], i) for i in range(len(res))]
        heapq.heapify(heap)
        for _ in range(k):
            val, idx = heapq.heappop(heap)
            val *= multiplier
            res[idx] = val
            heapq.heappush(heap, (val, idx))
        return res
