class Solution:
    def maxSubarraySumBoundedLength(self, nums: List[int], minLen: int, maxLen: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dq: deque[int] = deque()
        best = -10**30
        for end in range(minLen, n + 1):
            add = end - minLen
            while dq and pref[dq[-1]] >= pref[add]:
                dq.pop()
            dq.append(add)
            while dq[0] < end - maxLen:
                dq.popleft()
            val = pref[end] - pref[dq[0]]
            if val > best:
                best = val
        return best
