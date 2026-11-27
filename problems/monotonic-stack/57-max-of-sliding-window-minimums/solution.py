class Solution:
    def maxOfWindowMinimums(self, nums: List[int], k: int) -> int:
        dq: deque[int] = deque()
        best = -10**18
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] >= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                val = nums[dq[0]]
                if val > best:
                    best = val
        return best
