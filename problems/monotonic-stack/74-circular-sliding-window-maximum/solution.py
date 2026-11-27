class Solution:
    def circularMaxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        res = [0] * n
        dq = deque()
        for idx in range(n + k - 1):
            val = nums[idx % n]
            while dq and nums[dq[-1] % n] <= val:
                dq.pop()
            dq.append(idx)
            if dq[0] <= idx - k:
                dq.popleft()
            if idx >= k - 1:
                res[idx - k + 1] = nums[dq[0] % n]
        return res
