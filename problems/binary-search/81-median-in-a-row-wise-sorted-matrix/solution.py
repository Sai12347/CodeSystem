class Solution:
    def matrixMedian(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        lo = min(row[0] for row in mat)
        hi = max(row[-1] for row in mat)
        need = (m * n + 1) // 2
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            for row in mat:
                cnt += bisect.bisect_right(row, mid)
            if cnt >= need:
                hi = mid
            else:
                lo = mid + 1
        return lo
