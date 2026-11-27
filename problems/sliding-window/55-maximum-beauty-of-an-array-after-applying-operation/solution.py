class Solution:
    def maximumBeauty(self, nums: List[int], k: int) -> int:
        nums.sort()
        limit = 2 * k
        left = 0
        best = 0
        for right, val in enumerate(nums):
            while val - nums[left] > limit:
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
