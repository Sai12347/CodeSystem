class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        used_bits = 0
        l = 0
        best = 1
        for r, val in enumerate(nums):
            while (used_bits & val) != 0:
                used_bits ^= nums[l]
                l += 1
            used_bits |= val
            if r - l + 1 > best:
                best = r - l + 1
        return best
