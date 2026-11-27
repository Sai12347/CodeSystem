class Solution:
    def findCeilMatrix(self, mat: List[List[int]], target: int) -> int:
        m, n = len(mat), len(mat[0])
        lo, hi = 0, m * n - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = mat[mid // n][mid % n]
            if val >= target:
                ans = val
                hi = mid - 1
            else:
                lo = mid + 1
        return ans
