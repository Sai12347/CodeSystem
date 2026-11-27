class Solution:
    def maxBoundedGapSubsequence(self, nums: List[int], minGap: int, maxGap: int) -> int:
        n = len(nums)
        dp = [0] * n
        best = -10**30
        for i in range(n):
            lo = max(0, i - maxGap)
            hi = i - minGap
            prev_best = 0
            for j in range(lo, hi + 1):
                if dp[j] > prev_best:
                    prev_best = dp[j]
            dp[i] = nums[i] + prev_best
            if dp[i] > best:
                best = dp[i]
        return best
