class Solution:
    def countInRange(self, matrix: List[List[int]], low: int, high: int) -> int:
        m, n = len(matrix), len(matrix[0])

        def count_le(bound: int) -> int:
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= bound:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            return cnt

        def count_lt(bound: int) -> int:
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] < bound:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            return cnt

        return count_le(high) - count_lt(low)
