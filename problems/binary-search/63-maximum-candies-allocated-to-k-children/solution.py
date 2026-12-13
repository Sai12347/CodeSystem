class Solution:
    def maximumCandies(self, candies: List[int], k: int) -> int:
        total = sum(candies)
        if total < k:
            return 0
        lo, hi = 1, min(max(candies), total // k)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            cnt = 0
            for c in candies:
                cnt += c // mid
                if cnt >= k:
                    break
            if cnt >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo
