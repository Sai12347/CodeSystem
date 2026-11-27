class Solution:
    def kthSmallestAdditionTable(self, rowVals: List[int], colVals: List[int], k: int) -> int:
        m, n = len(rowVals), len(colVals)
        lo = rowVals[0] + colVals[0]
        hi = rowVals[-1] + colVals[-1]
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            j = n - 1
            for a in rowVals:
                while j >= 0 and a + colVals[j] > mid:
                    j -= 1
                if j < 0:
                    break
                cnt += j + 1
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
