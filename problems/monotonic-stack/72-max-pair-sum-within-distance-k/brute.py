class Solution:
    def maxPairSumWithinK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n <= 600:
            ans = -10**30
            for j in range(1, n):
                lo = max(0, j - k)
                for i in range(lo, j):
                    s = nums[i] + nums[j]
                    if s > ans:
                        ans = s
            return ans
        heap = [(-nums[0], 0)]
        ans = -10**30
        for j in range(1, n):
            while heap[0][1] < j - k:
                heapq.heappop(heap)
            cand = -heap[0][0] + nums[j]
            if cand > ans:
                ans = cand
            heapq.heappush(heap, (-nums[j], j))
        return ans
