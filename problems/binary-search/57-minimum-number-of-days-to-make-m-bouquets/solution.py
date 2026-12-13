class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1
        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            bouquets = 0
            consec = 0
            for d in bloomDay:
                if d <= mid:
                    consec += 1
                    if consec == k:
                        bouquets += 1
                        consec = 0
                else:
                    consec = 0
            if bouquets >= m:
                hi = mid
            else:
                lo = mid + 1
        return lo
