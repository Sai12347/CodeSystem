class Solution:
    def shortestSubarrayRangeAtLeastK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        left = 0
        best = n + 1
        for right, x in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(right)
            min_dq.append(right)
            while left <= right and nums[max_dq[0]] - nums[min_dq[0]] >= k:
                length = right - left + 1
                if length < best:
                    best = length
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
        return best if best <= n else -1
