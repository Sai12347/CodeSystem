class Solution:
    def maxSubarraySumBoundedLength(self, nums: List[int], minLen: int, maxLen: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        best = -10**30
        for end in range(minLen, n + 1):
            lo = max(0, end - maxLen)
            hi = end - minLen
            for l in range(lo, hi + 1):
                val = pref[end] - pref[l]
                if val > best:
                    best = val
        return best
