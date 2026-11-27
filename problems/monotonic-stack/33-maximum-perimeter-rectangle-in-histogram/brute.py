class Solution:
    def maxRectanglePerimeter(self, heights: List[int]) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            mn = heights[i]
            for j in range(i, n):
                if heights[j] < mn:
                    mn = heights[j]
                perim = 2 * (mn + (j - i + 1))
                if perim > best:
                    best = perim
        return best
