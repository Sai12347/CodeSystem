class Solution:
    def closestInRotated(self, nums: List[int], target: int) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo

        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(p + mid) % n] < target:
                lo = mid + 1
            else:
                hi = mid

        if lo == 0:
            return nums[p]
        if lo == n:
            return nums[(p + n - 1) % n]
        left_val = nums[(p + lo - 1) % n]
        right_val = nums[(p + lo) % n]
        if abs(left_val - target) <= abs(right_val - target):
            return left_val
        return right_val
