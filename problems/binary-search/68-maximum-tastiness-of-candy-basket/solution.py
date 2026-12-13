class Solution:
    def maximumTastiness(self, price: List[int], k: int) -> int:
        arr = sorted(price)
        lo, hi = 0, (arr[-1] - arr[0]) // (k - 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            cnt = 1
            last = arr[0]
            for x in arr[1:]:
                if x - last >= mid:
                    cnt += 1
                    last = x
                    if cnt == k:
                        break
            if cnt >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo
