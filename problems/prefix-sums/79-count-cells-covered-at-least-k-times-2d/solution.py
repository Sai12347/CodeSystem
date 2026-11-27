class Solution:
    def countCoveredCells(self, m: int, n: int, rects: List[List[int]], k: int) -> int:
        diff = [[0] * (n + 2) for _ in range(m + 2)]
        for r1, c1, r2, c2 in rects:
            diff[r1 + 1][c1 + 1] += 1
            diff[r1 + 1][c2 + 2] -= 1
            diff[r2 + 2][c1 + 1] -= 1
            diff[r2 + 2][c2 + 2] += 1
        ans = 0
        for r in range(1, m + 1):
            row = diff[r]
            prev = diff[r - 1]
            for c in range(1, n + 1):
                row[c] += prev[c] + row[c - 1] - prev[c - 1]
                if row[c] >= k:
                    ans += 1
        return ans
