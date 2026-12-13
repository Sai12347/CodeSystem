class Solution:
    def findMissingInRotated(self, nums: List[int]) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo
        start = nums[p]

        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(p + mid) % n] == start + mid:
                lo = mid + 1
            else:
                hi = mid
        return start + lo
