class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        lo, hi = 0, max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            pref = 0
            ok = True
            for i, x in enumerate(nums):
                pref += x
                if pref > mid * (i + 1):
                    ok = False
                    break
            if ok:
                hi = mid
            else:
                lo = mid + 1
        return lo
