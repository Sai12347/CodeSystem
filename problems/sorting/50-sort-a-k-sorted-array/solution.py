class Solution:
    def sortKSortedArray(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        heap = nums[: min(k + 1, n)]
        heapq.heapify(heap)
        res = []
        for i in range(k + 1, n):
            res.append(heapq.heappushpop(heap, nums[i]))
        while heap:
            res.append(heapq.heappop(heap))
        return res
