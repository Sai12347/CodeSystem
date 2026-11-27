class Solution:
    def longestLeftmostMin(self, nums: List[int]) -> int:
        n = len(nums)
        best = 1
        for l in range(n):
            first = nums[l]
            r = l
            while r < n and nums[r] >= first:
                r += 1
            best = max(best, r - l)
        return best
