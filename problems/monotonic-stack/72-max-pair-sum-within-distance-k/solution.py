class Solution:
    def maxPairSumWithinK(self, nums: List[int], k: int) -> int:
        dq = deque([0])
        ans = -10**30
        for j in range(1, len(nums)):
            while dq and dq[0] < j - k:
                dq.popleft()
            cand = nums[dq[0]] + nums[j]
            if cand > ans:
                ans = cand
            while dq and nums[dq[-1]] <= nums[j]:
                dq.pop()
            dq.append(j)
        return ans
