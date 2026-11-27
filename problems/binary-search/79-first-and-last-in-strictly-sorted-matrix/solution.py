class Solution:
    def searchRangeMatrix(self, matrix: List[List[int]], target: int) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        total = m * n

        lo, hi = 0, total
        while lo < hi:
            mid = (lo + hi) // 2
            if matrix[mid // n][mid % n] < target:
                lo = mid + 1
            else:
                hi = mid
        first = lo
        if first == total or matrix[first // n][first % n] != target:
            return [-1, -1, -1, -1]

        lo, hi = first, total
        while lo < hi:
            mid = (lo + hi) // 2
            if matrix[mid // n][mid % n] <= target:
                lo = mid + 1
            else:
                hi = mid
        last = lo - 1
        return [first // n, first % n, last // n, last % n]
