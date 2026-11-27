class Solution:
    def largestCheckerboardRectangle(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        alt_run = [[1] * n for _ in range(m)]
        for r in range(m):
            for c in range(n - 2, -1, -1):
                if matrix[r][c] != matrix[r][c + 1]:
                    alt_run[r][c] = alt_run[r][c + 1] + 1
        best = 1
        for r1 in range(m):
            for c1 in range(n):
                start = matrix[r1][c1]
                min_w = n
                for r2 in range(r1, m):
                    expected = start ^ ((r2 - r1) & 1)
                    if matrix[r2][c1] != expected:
                        break
                    if alt_run[r2][c1] < min_w:
                        min_w = alt_run[r2][c1]
                    area = (r2 - r1 + 1) * min_w
                    if area > best:
                        best = area
        return best
