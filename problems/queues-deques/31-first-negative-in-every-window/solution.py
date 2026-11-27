class Solution:
    def firstNegativeInWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        q = deque()
        res = []
        for i, x in enumerate(nums):
            if x < 0:
                q.append(i)
            if i >= k - 1:
                while q and q[0] <= i - k:
                    q.popleft()
                res.append(nums[q[0]] if q else 0)
        return res
