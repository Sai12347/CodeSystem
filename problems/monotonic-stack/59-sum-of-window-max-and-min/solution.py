class Solution:
    def sumWindowMaxMin(self, nums: List[int], k: int) -> int:
        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        total = 0
        for i, x in enumerate(nums):
            while max_dq and max_dq[0] <= i - k:
                max_dq.popleft()
            while min_dq and min_dq[0] <= i - k:
                min_dq.popleft()
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(i)
            min_dq.append(i)
            if i >= k - 1:
                total += nums[max_dq[0]] + nums[min_dq[0]]
        return total
