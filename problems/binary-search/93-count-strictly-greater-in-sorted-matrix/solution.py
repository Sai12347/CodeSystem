class Solution:
    def countStrictlyGreater(self, matrix: List[List[int]], target: int) -> int:
        m, n = len(matrix), len(matrix[0])
        r, c = 0, n - 1
        cnt = 0
        while r < m and c >= 0:
            if matrix[r][c] > target:
                cnt += m - r
                c -= 1
            else:
                r += 1
        return cnt
