class Solution:
    def maxIndexDiffInWindow(self, nums: List[int], k: int) -> List[int]:
        from collections import deque
        max_q = deque()
        min_q = deque()
        res = []
        for i, x in enumerate(nums):
            while max_q and nums[max_q[-1]] < x:
                max_q.pop()
            max_q.append(i)
            while min_q and nums[min_q[-1]] > x:
                min_q.pop()
            min_q.append(i)
            if max_q[0] <= i - k:
                max_q.popleft()
            if min_q[0] <= i - k:
                min_q.popleft()
            if i >= k - 1:
                res.append(max_q[0] - min_q[0])
        return res
