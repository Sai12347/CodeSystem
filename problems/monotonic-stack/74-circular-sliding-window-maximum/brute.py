class Solution:
    def circularMaxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        if n <= 500:
            return [max(nums[(i + j) % n] for j in range(k)) for i in range(n)]
        res = [0] * n
        heap = []
        for idx in range(n + k - 1):
            heapq.heappush(heap, (-nums[idx % n], idx))
            while heap[0][1] <= idx - k:
                heapq.heappop(heap)
            if idx >= k - 1:
                res[idx - k + 1] = -heap[0][0]
        return res
