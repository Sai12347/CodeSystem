class Solution:
    def kthLargest(self, matrix: List[List[int]], k: int) -> int:
        m, n = len(matrix), len(matrix[0])
        target_rank = m * n - k + 1
        lo, hi = matrix[0][0], matrix[m - 1][n - 1]
        while lo < hi:
            mid = (lo + hi) // 2
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= mid:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            if cnt >= target_rank:
                hi = mid
            else:
                lo = mid + 1
        return lo
