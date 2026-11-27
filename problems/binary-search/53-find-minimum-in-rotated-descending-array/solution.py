class Solution:
    def findMinRotatedDescending(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if nums[mid] <= nums[0]:
                lo = mid
            else:
                hi = mid - 1
        return nums[lo]
