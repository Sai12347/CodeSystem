class Solution:
    def maxCellAfter2DAdditions(self, m: int, n: int, updates: List[List[int]]) -> int:
        diff = [[0] * (n + 2) for _ in range(m + 2)]
        for r1, c1, r2, c2, val in updates:
            diff[r1 + 1][c1 + 1] += val
            diff[r1 + 1][c2 + 2] -= val
            diff[r2 + 2][c1 + 1] -= val
            diff[r2 + 2][c2 + 2] += val
        best = None
        for r in range(1, m + 1):
            row = diff[r]
            prev = diff[r - 1]
            for c in range(1, n + 1):
                row[c] += prev[c] + row[c - 1] - prev[c - 1]
                if best is None or row[c] > best:
                    best = row[c]
        return best
