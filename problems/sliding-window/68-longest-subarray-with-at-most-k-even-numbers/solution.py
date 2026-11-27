class Solution:
    def longestSubarrayAtMostKEvens(self, nums: List[int], k: int) -> int:
        left = 0
        evens = 0
        best = 0
        for right, val in enumerate(nums):
            if (val & 1) == 0:
                evens += 1
            while evens > k:
                if (nums[left] & 1) == 0:
                    evens -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
