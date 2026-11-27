class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        n = len(points)
        best = -10**18
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                if xj - xi > k:
                    break
                val = yi + yj + (xj - xi)
                if val > best:
                    best = val
        return best
