class Solution:
    def countLessOrEqual(self, matrix: List[List[int]], target: int) -> int:
        m, n = len(matrix), len(matrix[0])
        r, c = m - 1, 0
        cnt = 0
        while r >= 0 and c < n:
            if matrix[r][c] <= target:
                cnt += r + 1
                c += 1
            else:
                r -= 1
        return cnt
