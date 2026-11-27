class Solution:
    def longestSubarrayWithProductAtMostK(self, nums: List[int], k: int) -> int:
        if k == 0:
            return 0
        prod = 1
        left = 0
        best = 0
        for right, val in enumerate(nums):
            if val > k:
                prod = 1
                left = right + 1
                continue
            while prod > k // val:
                prod //= nums[left]
                left += 1
            prod *= val
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
