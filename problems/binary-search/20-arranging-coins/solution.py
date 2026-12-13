class Solution:
    def arrangeCoins(self, n: int) -> int:
        lo, hi = 1, n
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            need = mid * (mid + 1) // 2
            if need <= n:
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans
