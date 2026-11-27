class Solution:
    def rightmostColumnWithZero(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        ans = -1
        r, c = 0, 0
        while r < m and c < n:
            if mat[r][c] == 0:
                ans = c
                c += 1
            else:
                r += 1
        return ans
