class Solution:
    def slidingWindowMaxIndex(self, nums: List[int], k: int) -> List[int]:
        dq: deque[int] = deque()
        res: List[int] = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(dq[0])
        return res
