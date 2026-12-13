class Solution:
    def medianOfRotated(self, nums: List[int]) -> float:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo
        if n % 2 == 1:
            return float(nums[(p + n // 2) % n])
        a = nums[(p + n // 2 - 1) % n]
        b = nums[(p + n // 2) % n]
        return (a + b) / 2.0
