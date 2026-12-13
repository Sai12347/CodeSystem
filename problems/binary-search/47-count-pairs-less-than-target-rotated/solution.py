class Solution:
    def countPairsLessThanTarget(self, nums: List[int], target: int) -> int:
        n = len(nums)
        if n < 2:
            return 0
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo

        ans = 0
        l, r = 0, n - 1
        while l < r:
            if nums[(p + l) % n] + nums[(p + r) % n] < target:
                ans += r - l
                l += 1
            else:
                r -= 1
        return ans
