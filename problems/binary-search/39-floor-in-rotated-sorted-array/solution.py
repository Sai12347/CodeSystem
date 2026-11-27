class Solution:
    def findFloor(self, nums: List[int], target: int) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(pivot + mid) % n] <= target:
                lo = mid + 1
            else:
                hi = mid
        return -1 if lo == 0 else nums[(pivot + lo - 1) % n]
