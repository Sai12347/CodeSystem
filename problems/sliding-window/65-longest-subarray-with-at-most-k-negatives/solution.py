class Solution:
    def longestSubarrayAtMostKNegatives(self, nums: List[int], k: int) -> int:
        left = 0
        negs = 0
        best = 0
        for right, val in enumerate(nums):
            if val < 0:
                negs += 1
            while negs > k:
                if nums[left] < 0:
                    negs -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
