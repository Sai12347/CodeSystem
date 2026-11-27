class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        lo, hi = 0, len(nums)
        base = nums[0]
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] - base - mid < k:
                lo = mid + 1
            else:
                hi = mid
        return base + lo - 1 + k
