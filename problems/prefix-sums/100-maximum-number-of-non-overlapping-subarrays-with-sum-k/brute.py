class Solution:
    def maxNonOverlapping(self, nums: List[int], target: int) -> int:
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            best = dp[i - 1]
            for j in range(i):
                if pref[i] - pref[j] == target:
                    if dp[j] + 1 > best:
                        best = dp[j] + 1
            dp[i] = best
        return dp[n]
