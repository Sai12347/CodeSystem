class Solution:
    def largestUniformRectangle(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        right_run = [[1] * n for _ in range(m)]
        for r in range(m):
            for c in range(n - 2, -1, -1):
                if matrix[r][c] == matrix[r][c + 1]:
                    right_run[r][c] = right_run[r][c + 1] + 1
        best = 1
        for r1 in range(m):
            for c1 in range(n):
                val = matrix[r1][c1]
                min_w = n
                for r2 in range(r1, m):
                    if matrix[r2][c1] != val:
                        break
                    if right_run[r2][c1] < min_w:
                        min_w = right_run[r2][c1]
                    area = (r2 - r1 + 1) * min_w
                    if area > best:
                        best = area
        return best
