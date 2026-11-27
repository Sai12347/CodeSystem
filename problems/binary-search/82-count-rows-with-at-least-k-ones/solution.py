class Solution:
    def countRowsWithAtLeastKOnes(self, mat: List[List[int]], k: int) -> int:
        n = len(mat[0])
        ans = 0
        for row in mat:
            lo, hi = 0, n
            while lo < hi:
                mid = (lo + hi) // 2
                if row[mid] == 0:
                    lo = mid + 1
                else:
                    hi = mid
            if n - lo >= k:
                ans += 1
        return ans
