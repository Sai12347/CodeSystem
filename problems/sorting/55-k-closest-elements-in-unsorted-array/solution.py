class Solution:
    def kClosestElements(self, nums: List[int], k: int, target: int) -> List[int]:
        heap: List[tuple[int, int]] = []
        for x in nums:
            entry = (-abs(x - target), -x)
            if len(heap) < k:
                heapq.heappush(heap, entry)
            elif entry > heap[0]:
                heapq.heapreplace(heap, entry)
        res = [-x for _, x in heap]
        res.sort()
        return res
