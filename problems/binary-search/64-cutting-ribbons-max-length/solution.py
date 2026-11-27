class Solution:
    def maxLength(self, ribbons: List[int], k: int) -> int:
        lo, hi = 0, max(ribbons)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            pieces = 0
            for r in ribbons:
                pieces += r // mid
                if pieces >= k:
                    break
            if pieces >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo
