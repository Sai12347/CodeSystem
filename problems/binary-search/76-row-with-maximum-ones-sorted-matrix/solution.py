class Solution:
    def rowWithMaxOnes(self, mat: List[List[int]]) -> int:
        m, n = len(mat), len(mat[0])
        best_row = 0
        r, c = 0, n - 1
        while r < m and c >= 0:
            if mat[r][c] == 1:
                best_row = r
                c -= 1
            else:
                r += 1
        return best_row
