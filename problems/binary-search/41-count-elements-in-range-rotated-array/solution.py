class Solution:
    def countInRange(self, nums: List[int], low: int, high: int) -> int:
        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo

        l, r = 0, n
        while l < r:
            mid = (l + r) // 2
            if nums[(pivot + mid) % n] < low:
                l = mid + 1
            else:
                r = mid
        left = l

        l, r = 0, n
        while l < r:
            mid = (l + r) // 2
            if nums[(pivot + mid) % n] <= high:
                l = mid + 1
            else:
                r = mid
        return l - left
