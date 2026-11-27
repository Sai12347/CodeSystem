class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        dp1 = dp2 = dp3 = 0
        for x in nums:
            dp1 += 0 if x == 1 else 1
            dp2 = min(dp1, dp2 + (0 if x == 2 else 1))
            dp3 = min(dp2, dp3 + (0 if x == 3 else 1))
        return dp3
