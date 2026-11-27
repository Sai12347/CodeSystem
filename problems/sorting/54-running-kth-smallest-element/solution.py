class Solution:
    def runningKthSmallest(self, nums: List[int], k: int) -> List[int]:
        max_heap: List[int] = []
        res: List[int] = []
        for x in nums:
            if len(max_heap) < k:
                heapq.heappush(max_heap, -x)
            elif x < -max_heap[0]:
                heapq.heapreplace(max_heap, -x)
            res.append(-max_heap[0] if len(max_heap) == k else -1)
        return res
