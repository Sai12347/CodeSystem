class Solution:
    def largestSquareArea(self, heights: List[int]) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            mn = heights[i]
            for j in range(i, n):
                if heights[j] < mn:
                    mn = heights[j]
                side = mn if mn < (j - i + 1) else (j - i + 1)
                if side > best:
                    best = side
        return best * best
