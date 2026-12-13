class Solution:
    def searchNearlySorted(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if mid - 1 >= lo and nums[mid - 1] == target:
                return mid - 1
            if mid + 1 <= hi and nums[mid + 1] == target:
                return mid + 1
            if nums[mid] > target:
                hi = mid - 2
            else:
                lo = mid + 2
        return -1
