class Solution:
    def kthSmallestSquareSum(self, m: int, n: int, k: int) -> int:
        if m > n:
            m, n = n, m
        lo = 2
        hi = m * m + n * n
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            j = n
            for i in range(1, m + 1):
                i2 = i * i
                while j >= 1 and i2 + j * j > mid:
                    j -= 1
                if j == 0:
                    break
                cnt += j
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
