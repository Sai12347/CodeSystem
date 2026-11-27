class Solution:
    def longestRightmostMax(self, nums: List[int]) -> int:
        n = len(nums)
        best = 1
        for r in range(n):
            last = nums[r]
            l = r
            while l >= 0 and nums[l] <= last:
                l -= 1
            best = max(best, r - l)
        return best
