class Solution:
    def circularWindowMax(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        n = len(nums)
        extended = nums + nums[:k - 1]
        dq = deque()
        res = []
        for i, x in enumerate(extended):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and extended[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(extended[dq[0]])
        return res
