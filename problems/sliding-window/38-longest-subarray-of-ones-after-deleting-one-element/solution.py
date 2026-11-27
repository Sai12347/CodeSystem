class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        l = 0
        zeros = 0
        best = 0
        for r, val in enumerate(nums):
            if val == 0:
                zeros += 1
            while zeros > 1:
                if nums[l] == 0:
                    zeros -= 1
                l += 1
            if r - l > best:
                best = r - l
        return best
