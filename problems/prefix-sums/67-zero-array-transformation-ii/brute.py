class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        n = len(nums)
        def ok(k: int) -> bool:
            diff = [0] * (n + 1)
            for l, r, val in queries[:k]:
                diff[l] += val
                diff[r + 1] -= val
            cur = 0
            for i, need in enumerate(nums):
                cur += diff[i]
                if cur < need:
                    return False
            return True
        lo, hi = 0, len(queries)
        if not ok(hi):
            return -1
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
